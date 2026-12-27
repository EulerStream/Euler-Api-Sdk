"""
Surface tests for the TikTokApiSdk Python package.

TikTokApiSdk ships TikTok without TikTok LIVE, plus the account groups. The LIVE
groups are in TikTokLiveApiSdk, and EulerApiSdk has everything. The split is
decided by spec/packages.json. These tests pin the outcome, and check that the
package installs nothing but its own import package.

Run with: python test/test_surface.py
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PACKAGE_DIR = os.path.join(HERE, "..")

sys.path.insert(0, PACKAGE_DIR)

PACKAGE = "TikTokApiSdk"

REQUIRED = [
    "accounts",
    "authentication",
    "analytics",
    "tik_tok",
    "tik_tok_users",
    "tik_tok_videos",
    "tik_tok_search",
    "tik_tok_signing",
    "tik_tok_captchas",
    # Respelled for Python in common/tag_names.json; unrespelled it would be
    # api.tik_tok_o_auth.
    "tik_tok_oauth",
]

NOT_HERE = ["tik_tok_web_socket_api", "spiral"]

# No total is asserted. A new "TikTok ..." tag joins this package automatically
# (spec/packages.json), and a fixed count would fail the build, and with it
# every release, the day the server adds one.

passed = 0
failed = 0


def run_test(name, fn):
    """Run a single test function, tracking pass/fail."""
    global passed, failed
    print(f"  {name} ... ", end="")
    try:
        fn()
        print("OK")
        passed += 1
    except Exception as exc:
        print(f"FAILED: {exc}")
        failed += 1


def load_api_modules():
    with open(os.path.join(HERE, "sdk_manifest.json"), encoding="utf-8") as fh:
        return json.load(fh)["api_modules"]


def test_tiktok_and_account_groups_present():
    modules = load_api_modules()
    for name in REQUIRED:
        assert name in modules, f"{PACKAGE} should include api.{name}"
    assert "tik_tok_o_auth" not in modules, "the TikTok OAuth tag reached the generator unrespelled"


def test_live_and_other_platform_groups_absent():
    # Covers the TikTok LIVE groups and every other platform's, which are all
    # tagged "<Platform> LIVE" in the spec.
    for name in load_api_modules():
        assert "_live" not in name, f"{PACKAGE} must not include api.{name}"
        assert name not in NOT_HERE, f"{PACKAGE} must not include api.{name}"


def test_installs_only_its_own_import_package():
    # The package must not install anything under another import name. In
    # particular it must not provide ``EulerApiSdk``: that folder belongs to the
    # full SDK, and writing into it breaks programs that use both in the same
    # environment.
    import tomllib

    with open(os.path.join(PACKAGE_DIR, "pyproject.toml"), "rb") as fh:
        packages = tomllib.load(fh)["tool"]["poetry"]["packages"]
    assert packages == [{"include": PACKAGE}], f"pyproject.toml installs {packages}"


def test_version_comes_from_the_package_version_file():
    # Each package has its own version.txt; the generator's placeholder version
    # in pyproject.toml must have been replaced with it.
    import tomllib

    with open(os.path.join(PACKAGE_DIR, "version.txt"), encoding="utf-8") as fh:
        expected = fh.read().strip()
    with open(os.path.join(PACKAGE_DIR, "pyproject.toml"), "rb") as fh:
        actual = tomllib.load(fh)["tool"]["poetry"]["version"]
    assert actual == expected, f"pyproject.toml has version {actual}, version.txt has {expected}"


if __name__ == "__main__":
    tests = [
        ("TikTok and account groups are present", test_tiktok_and_account_groups_present),
        ("LIVE and other platforms' groups are absent", test_live_and_other_platform_groups_absent),
        ("Installs only its own import package", test_installs_only_its_own_import_package),
        ("Version comes from the package's version.txt", test_version_comes_from_the_package_version_file),
    ]

    print(f"\nRunning {len(tests)} surface tests...\n")
    for name, fn in tests:
        run_test(name, fn)

    print(f"\n{passed} passed, {failed} failed, {passed + failed} total\n")

    if failed > 0:
        sys.exit(1)
    else:
        print("All tests passed.")
