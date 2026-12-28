#!/usr/bin/env python3
"""
Compile, zipalign (4-byte uncompressed resources.arsc), and sign (APK Signature Scheme v1+v2+v3)
AnyconsBrightPatch.apk using standard Android SDK build-tools + JDK 21 (no Gradle daemon needed).

Works both locally and in GitHub Actions using standard JAVA_HOME and ANDROID_SDK_ROOT / ANDROID_HOME.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
APP_MAIN = REPO_ROOT / "app" / "src" / "main"


def find_first(roots: list[Path], filename: str) -> Path:
    for r in roots:
        if not r.exists():
            continue
        for p in sorted(r.rglob(filename), reverse=True):
            if p.is_file():
                return p
    raise FileNotFoundError(f"Could not locate {filename} in {[str(r) for r in roots]}")


def locate_toolchain() -> dict[str, Path]:
    java_roots = []
    if os.environ.get("JAVA_HOME"):
        java_roots.append(Path(os.environ["JAVA_HOME"]))
    javac_on_path = shutil.which("javac")
    if javac_on_path:
        java_roots.append(Path(javac_on_path).resolve().parent.parent)

    sdk_roots = []
    for env_k in ("ANDROID_SDK_ROOT", "ANDROID_HOME"):
        if os.environ.get(env_k):
            sdk_roots.append(Path(os.environ[env_k]))
    if not sdk_roots:
        raise RuntimeError("Set ANDROID_SDK_ROOT or ANDROID_HOME to your Android SDK directory.")

    javac = find_first(java_roots, "javac")
    java_bin = javac.parent
    aapt2 = find_first([r / "build-tools" for r in sdk_roots] + sdk_roots, "aapt2")
    zipalign = find_first([r / "build-tools" for r in sdk_roots] + sdk_roots, "zipalign")
    d8_jar = find_first([r / "build-tools" for r in sdk_roots] + sdk_roots, "d8.jar")
    apksigner_jar = find_first([r / "build-tools" for r in sdk_roots] + sdk_roots, "apksigner.jar")
    android_jar = find_first([r / "platforms" for r in sdk_roots] + sdk_roots, "android.jar")

    return {
        "java": java_bin / "java",
        "javac": javac,
        "keytool": java_bin / "keytool",
        "aapt2": aapt2,
        "zipalign": zipalign,
        "d8_jar": d8_jar,
        "apksigner_jar": apksigner_jar,
        "android_jar": android_jar,
    }


def run(cmd: list[str], cwd: Path | None = None) -> str:
    proc = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed ({proc.returncode}): {' '.join(cmd)}\n{proc.stdout}")
    return proc.stdout


def ensure_keystore(keytool: Path, ks_path: Path, ks_pass: str, alias: str) -> None:
    if ks_path.exists():
        return
    ks_path.parent.mkdir(parents=True, exist_ok=True)
    run([
        str(keytool), "-genkeypair", "-v",
        "-keystore", str(ks_path),
        "-storepass", ks_pass,
        "-keypass", ks_pass,
        "-alias", alias,
        "-keyalg", "RSA",
        "-keysize", "2048",
        "-validity", "10000",
        "-dname", "CN=AnyconsBrightPatch, OU=Personal, O=ooobread, L=Local, S=Local, C=CN",
    ])


def main() -> int:
    parser = argparse.ArgumentParser(description="Build & sign AnyconsBrightPatch.apk")
    parser.add_argument("--output", default=str(REPO_ROOT / "AnyconsBrightPatch.apk"), help="Output signed APK path.")
    parser.add_argument(
        "--keystore",
        default=os.environ.get("KEYSTORE_PATH", str(Path(tempfile.gettempdir()) / "anycons_patch.jks")),
        help="Keystore path (kept outside repo).",
    )
    parser.add_argument("--ks-pass", default=os.environ.get("KEYSTORE_PASS", "anycons_bright_patch"))
    parser.add_argument("--key-alias", default=os.environ.get("KEY_ALIAS", "patch"))
    args = parser.parse_args()

    tc = locate_toolchain()
    out_apk = Path(args.output).resolve()
    ks_path = Path(args.keystore).resolve()
    ensure_keystore(tc["keytool"], ks_path, args.ks_pass, args.key_alias)

    with tempfile.TemporaryDirectory(prefix="anycons_apk_build_") as tmp:
        work = Path(tmp)
        res_zip = work / "compiled_res.zip"
        gen_java = work / "gen_java"
        classes_dir = work / "classes"
        dex_dir = work / "dex"
        unaligned_apk = work / "unaligned.apk"
        aligned_apk = work / "aligned.apk"
        gen_java.mkdir()
        classes_dir.mkdir()
        dex_dir.mkdir()

        print("[1/6] Compiling resources with aapt2...")
        run([str(tc["aapt2"]), "compile", "--dir", str(APP_MAIN / "res"), "-o", str(res_zip)])

        print("[2/6] Linking resources + assets + manifest with aapt2...")
        run([
            str(tc["aapt2"]), "link",
            "-o", str(unaligned_apk),
            "-I", str(tc["android_jar"]),
            "--manifest", str(APP_MAIN / "AndroidManifest.xml"),
            "-A", str(APP_MAIN / "assets"),
            "--java", str(gen_java),
            "--min-sdk-version", "26",
            "--target-sdk-version", "35",
            str(res_zip),
        ])

        print("[3/6] Compiling Java sources + R.java...")
        java_files = [str(p) for p in list((APP_MAIN / "java").rglob("*.java")) + list(gen_java.rglob("*.java"))]
        run([
            str(tc["javac"]),
            "--release", "11",
            "-cp", str(tc["android_jar"]),
            "-d", str(classes_dir),
            *java_files,
        ])

        print("[4/6] Dexing with d8 and appending classes.dex (preserving uncompressed resources.arsc)...")
        class_files = [str(p) for p in classes_dir.rglob("*.class")]
        run([
            str(tc["java"]), "-cp", str(tc["d8_jar"]),
            "com.android.tools.r8.D8",
            "--min-api", "26",
            "--lib", str(tc["android_jar"]),
            "--output", str(dex_dir),
            *class_files,
        ])
        dex_bytes = (dex_dir / "classes.dex").read_bytes()
        with zipfile.ZipFile(unaligned_apk, "a") as zf:
            zf.writestr("classes.dex", dex_bytes, compress_type=zipfile.ZIP_DEFLATED)

        print("[5/6] 4-byte aligning APK with zipalign...")
        run([str(tc["zipalign"]), "-p", "-f", "4", str(unaligned_apk), str(aligned_apk)])

        print("[6/6] Signing APK with apksigner (v1 + v2 + v3)...")
        out_apk.parent.mkdir(parents=True, exist_ok=True)
        run([
            str(tc["java"]), "-jar", str(tc["apksigner_jar"]), "sign",
            "--ks", str(ks_path),
            "--ks-pass", f"pass:{args.ks_pass}",
            "--ks-key-alias", args.key_alias,
            "--key-pass", f"pass:{args.ks_pass}",
            "--v1-signing-enabled", "true",
            "--v2-signing-enabled", "true",
            "--v3-signing-enabled", "true",
            "--out", str(out_apk),
            str(aligned_apk),
        ])
        # Remove optional .idsig sidecar inside repo
        idsig = Path(str(out_apk) + ".idsig")
        if idsig.exists():
            idsig.unlink()

    # Verify final APK
    run([str(tc["zipalign"]), "-c", "4", str(out_apk)])
    verify_out = run([str(tc["java"]), "-jar", str(tc["apksigner_jar"]), "verify", "--verbose", str(out_apk)])
    badging_out = run([str(tc["aapt2"]), "dump", "badging", str(out_apk)])
    print(f"\n[SUCCESS] Built & verified: {out_apk} ({out_apk.stat().st_size / 1024:.1f} KB)")
    print("[VERIFY] apksigner:\n" + "\n".join("  " + l for l in verify_out.splitlines()[:8]))
    print("[VERIFY] badging:\n" + "\n".join("  " + l for l in badging_out.splitlines()[:6]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
