# Security checks

The Android workflow performs these checks on the fetched upstream source and the resulting APK:

1. ClamAV updates its signature database and scans the source tree before compilation.
2. Gradle unit tests run before the APK is assembled.
3. The built APK's application ID is checked against `com.zl2github.zalithlauncher2`.
4. Android's `apksigner` verifies the APK signature.
5. ClamAV scans the final APK.

A clean ClamAV result means no match was found in the current signature database. It is not a guarantee that software is malware-free. Dependency and source-code review are still necessary.

The workflow builds the upstream debug variant and uses the debug signing configuration included with the upstream project. This is a development build, not a production Play Store release.

Report project-specific issues through the repository's Issues page. Do not post passwords, access tokens, signing keys, or personal account data.
