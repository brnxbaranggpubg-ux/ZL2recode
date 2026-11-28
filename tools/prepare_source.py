#!/usr/bin/env python3
"""Apply the ZL2 Recode package/name patch to a clean ZalithLauncher2 checkout."""

from __future__ import annotations

import re
import sys
from pathlib import Path


APPLICATION_ID = "com.zl2github.zalithlauncher2"


def replace_once(path: Path, old: str, new: str) -> None:
    data = path.read_text(encoding="utf-8")
    if new in data and old not in data:
        return
    count = data.count(old)
    if count != 1:
        raise SystemExit(
            f"Patch guard failed for {path}: expected exactly one occurrence "
            f"of {old!r}, found {count}."
        )
    path.write_text(data.replace(old, new, 1), encoding="utf-8")


def remove_once(path: Path, line: str) -> None:
    data = path.read_text(encoding="utf-8")
    if line not in data:
        return
    if data.count(line) != 1:
        raise SystemExit(f"Patch guard failed for {path}: duplicate {line!r}.")
    path.write_text(data.replace(line, "", 1), encoding="utf-8")


def set_property(path: Path, key: str, value: str) -> None:
    data = path.read_text(encoding="utf-8")
    pattern = re.compile(rf"^{re.escape(key)}=.*$", re.MULTILINE)
    replacement = f"{key}={value}"
    if pattern.search(data) is None:
        raise SystemExit(f"Missing Gradle property {key!r} in {path}.")
    path.write_text(pattern.sub(replacement, data, count=1), encoding="utf-8")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: prepare_source.py PATH_TO_UPSTREAM_CHECKOUT")

    source = Path(sys.argv[1]).resolve()
    app_gradle = source / "ZalithLauncher" / "build.gradle.kts"
    app_properties = source / "ZalithLauncher" / "gradle.properties"

    if not app_gradle.is_file() or not app_properties.is_file():
        raise SystemExit("This does not look like the expected ZalithLauncher2 source tree.")

    # Keep the Kotlin namespace unchanged; only the installed Android package changes.
    replace_once(
        app_gradle,
        "        applicationId = zalithPackageName",
        f'        applicationId = "{APPLICATION_ID}"',
    )

    # Remove the upstream suffixes so the installed package ID is exact in debug builds too.
    remove_once(app_gradle, '        applicationIdSuffix = ".v2"\n')
    remove_once(app_gradle, '            applicationIdSuffix = ".debug"\n')

    set_property(app_properties, "launcher_name", "ZL2-GitHub")
    set_property(app_properties, "launcher_app_name", "ZL2 GitHub")
    set_property(app_properties, "launcher_short_name", "ZL2G")
    set_property(app_properties, "url_home", "https://github.com/brnxbaranggpubg-ux/ZL2recode")
    set_property(app_properties, "launcher_version_code", "200060")
    set_property(app_properties, "launcher_version_name", "2.8.2-zl2.002")

    # Guard the requested account functionality: fail rather than silently build
    # if a future upstream change removes the Local account implementation.
    account_type = (source / "ZalithLauncher/src/main/java/com/movtery/zalithlauncher/game/account/AccountType.kt").read_text(encoding="utf-8")
    account_utils = (source / "ZalithLauncher/src/main/java/com/movtery/zalithlauncher/game/account/AccountUtils.kt").read_text(encoding="utf-8")
    account_ui = (source / "ZalithLauncher/src/main/java/com/movtery/zalithlauncher/ui/screens/content/elements/AccountElements.kt").read_text(encoding="utf-8")

    required = (
        ('LOCAL("Local")', account_type, "Local account type"),
        ("fun localLogin(", account_utils, "Local account creation"),
        ("fun getUUIDFromUserName(", account_utils, "Offline UUID generation"),
        ("fun LocalLoginDialog(", account_ui, "Local account dialog"),
    )
    for marker, content, description in required:
        if marker not in content:
            raise SystemExit(f"Upstream account feature check failed: {description} is missing.")

    print(f"Prepared upstream source for application ID: {APPLICATION_ID}")
    print("Verified: Local account type, account creation, UUID generation, and account dialog.")


if __name__ == "__main__":
    main()
