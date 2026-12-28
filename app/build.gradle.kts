plugins {
    id("com.android.application")
}

android {
    namespace = "com.ooobread.anycons.bright.patch"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.ooobread.anycons.bright.patch"
        minSdk = 26
        targetSdk = 35
        versionCode = 1
        versionName = "1.0.0"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_11
        targetCompatibility = JavaVersion.VERSION_11
    }
}
