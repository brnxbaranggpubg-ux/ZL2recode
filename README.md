# ZL2 Recode

An Android build wrapper for **ZalithLauncher2 2.8.2**, with a separate application ID:

`com.zl2github.zalithlauncher2`

## What this repository changes

- Builds from the upstream `2.8.2` source tag.
- Produces an ARM64-only APK (`arm64-v8a`) to avoid bundling unused x86 and 32-bit native runtimes.
- Changes the installed package ID to `com.zl2github.zalithlauncher2`.
- Changes the app display name to **ZL2 GitHub**.
- Keeps the upstream Local/offline profile implementation and Turkish translations.
- Verifies the package ID, ARM64 ABI and APK signature, and scans the fetched source and built APK with ClamAV.
- Publishes a versioned APK release when the workflow succeeds.

The Android namespace is intentionally left as `com.movtery.zalithlauncher` because the upstream source imports its generated `R` and `BuildConfig` classes using that namespace. Only the install-time application ID is changed.

## Offline profile behavior

The upstream launcher already includes Local account creation and offline profile UUID generation. Its current documentation says that, from version 2.4.0 onward, an offline account requires a valid Microsoft account to have been used first. This build preserves that upstream behavior; it does not remove authentication or game-ownership checks.

## Build

Push a commit to `main`, or start **Build Android APK** from the Actions tab. The workflow checks out the pinned upstream tag, applies the small package/name patch, builds the ARM64 debug variant, checks its package ID, ABI and signature, scans it, and publishes the APK if every required step passes.

The published APK targets 64-bit ARM Android devices (`arm64-v8a`).

The APK is named:

`com.zl2github.zalithlauncher2.apk`

## Upstream and license

- Upstream source: https://github.com/ZalithLauncher/ZalithLauncher2
- Upstream release: https://github.com/ZalithLauncher/ZalithLauncher2/releases/tag/2.8.2
- License: GPL-3.0-or-later. The upstream copyright and license notices are retained in the fetched source. The build wrapper in this repository is also distributed under GPL-3.0-or-later.

This repository contains the reproducible build patch and automation, not a second copy of the entire upstream source tree.
