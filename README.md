# Anycons Bright Patch（Niagara Launcher 增补图标包）

为 **Niagara Launcher（Anycons Bright 主题）** 打造的独立轻量补丁图标包（方案 1）：补齐未适配、复用通用兜底模板及“独苗”通用类别图标的 **85 款应用**，采用 `512×512` 矢量 SVG 渲染，像素级对齐 Anycons Bright 视觉规范。

<p>
  <a href="https://apps.obtainium.imranr.dev/redirect?r=obtainium%3A%2F%2Fadd%2Fhttps%3A%2F%2Fgithub.com%2Fooobread%2Fanycons-bright-patch">
    <img src="https://raw.githubusercontent.com/ImranR98/Obtainium/main/assets/graphics/badge_obtainium.png" alt="Get it on Obtainium" height="60">
  </a>
</p>

> **通过 Obtainium / ObtainX 一键订阅安装**：点击上方按钮或 [直接唤起 `obtainium://` 协议](https://apps.obtainium.imranr.dev/redirect?r=obtainium%3A%2F%2Fadd%2Fhttps%3A%2F%2Fgithub.com%2Fooobread%2Fanycons-bright-patch)（因 GitHub Markdown 会过滤非 `https://` 协议链接，故经 Obtainium 官方跳转页自动拉起 `obtainium://`）。  
> 原始协议地址：`obtainium://add/https://github.com/ooobread/anycons-bright-patch`

![Anycons Bright Patch Preview](docs/patch_preview_sheet.png)

## 特性
- **完整覆盖 85 款应用**：
  - `59` 款原本在 Niagara Anycons Bright 下复用通用模板的“撞脸”应用（如纯圆点、扳手、美元硬币、房屋、跑步小人、静态时钟、购物袋/车等）；
  - `20` 款只出现 1 次的“独苗”通用类别图标（如知乎、美团、铁路12306、携程旅行、中国国航、中国电信、FlClash、微信输入法、极空间、锐捷睿易等）；
  - `6` 款额外增补应用（`Antigravity`、`Pixel Text`、`小泰助手`、`AnyAuto`、`UnknownAuto`、`南网在线`）。
- **无损配合原生 Anycons Bright**：Niagara 全局继续保持内置 **Anycons → Bright**，仅对待补应用长按选图标，利用精确 `ComponentInfo{pkg/activity}` 的 `appfilter.xml` 自动置顶匹配。
- **Anycons Bright 视觉规范**：
  - 画布：`512×512` RGBA（圆外透明）
  - 外圆粉彩底板：直径 `480 px`（占比 `93.75%`，无外黑边），按品牌色相规整至高明度粉彩色域
  - 中心图形：收束于 `210–248 px` 安全区，纯白填充（`#FFFFFF`）+ 统一 `16–18 px` 圆头圆角深炭黑描边（`#1A1D24`）
- **完全兼容 Blueprint / Nova / ADW / Lawnchair**：同时提供 `res/xml/appfilter.xml` 与 `assets/appfilter.xml`、分类 `drawable.xml` 以及标准 Android Gradle 工程结构与 GitHub Actions 自动打包工作流。

## 安装与使用（Niagara Launcher）

1. **方式 A（推荐，自动追踪后续更新）**：在手机浏览器打开本页，点击顶部 **Get it on Obtainium** 徽章或 [通过 Obtainium / ObtainX 一键订阅安装](https://apps.obtainium.imranr.dev/redirect?r=obtainium%3A%2F%2Fadd%2Fhttps%3A%2F%2Fgithub.com%2Fooobread%2Fanycons-bright-patch)（对应协议：`obtainium://add/https://github.com/ooobread/anycons-bright-patch`）。
   **方式 B（手动安装）**：从本仓库 **Releases** 下载最新 `AnyconsBrightPatch.apk`（或本地构建后通过 `adb install -r AnyconsBrightPatch.apk` 安装）。
2. 在 Niagara Launcher 全局设置中**保持**「外观 → 图标包 → Anycons → Bright」。
3. 在应用列表中长按待替换应用 → 点击左侧图标 → 选择 **「Anycons Bright 补丁」**，专属图标会自动出现在推荐首位，点击即完成替换。
4. 可在 Niagara 中隐藏「Anycons Bright 补丁」主入口，不影响图标包正常使用。

## 目录结构

```text
anycons-bright-patch/
├── app/src/main/
│   ├── AndroidManifest.xml
│   ├── assets/{appfilter.xml, drawable.xml}
│   ├── java/com/ooobread/anycons/bright/patch/MainActivity.java
│   └── res/
│       ├── drawable-nodpi/*.png      # 85 枚 512x512 RGBA 图标 + ic_pack_logo.png
│       ├── values/{strings.xml, icon_pack.xml}
│       └── xml/{appfilter.xml, drawable.xml}
├── svg/*.svg                         # 全部可编辑 512x512 矢量源码
├── docs/patch_preview_sheet.png      # 85 枚新旧对比总览图
├── tools/
│   ├── apps_manifest.json            # 85 款应用包名 / Activity 清单
│   ├── icon_catalog.py               # SVG 矢量设计定义
│   ├── generate_icons.py             # SVG 生成与 PNG 渲染脚本
│   └── build_apk.py                  # 免 Gradle 极速编译、4 字节对齐与 v1/v2/v3 签名脚本
└── docs/github-actions-build.yml     # GitHub Actions CI 自动构建模板（移至 .github/workflows/build.yml 即可启用）
```

## 本地二次修改与打包

修改 `svg/<drawable>.svg` 后，只需运行两行命令即可在 3 秒内重新渲染并编译签名新 APK（依赖 Python `resvg-py`、`Pillow` 及 JDK 21 + Android SDK 35）：

```bash
python3 tools/generate_icons.py --render-only
python3 tools/build_apk.py --output AnyconsBrightPatch.apk
```
