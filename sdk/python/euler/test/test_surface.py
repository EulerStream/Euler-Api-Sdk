"""
Surface tests for the EulerApiSdk Python package.

EulerApiSdk is the full SDK: every API group in the spec. That makes it a
superset of TikTokApiSdk and TikTokLiveApiSdk, plus the platforms that are only
here. No total is asserted, so the spec can add groups without touching this
test. The package must also install nothing but its own import package.

Run with: python test/test_surface.py
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PACKAGE_DIR = os.path.join(HERE, "..")

sys.path.insert(0, PACKAGE_DIR)

PACKAGE = "EulerApiSdk"

ONLY_HERE = [
    "kick_live",
    "twitch_live",
    "you_tube_live",
    "shopee_live",
    "whatnot_live",
    # Respelled for Python in common/tag_names.json; unrespelled it would be
    # api.e_bay_live.
    "ebay_live",
    "spiral",
]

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


def manifest_modules(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)["api_modules"]


def test_every_platform_present():
    modules = load_api_modules()
    for name in ONLY_HERE:
        assert name in modules, f"{PACKAGE} should include api.{name}"
    for name in ("tik_tok_o_auth", "e_bay_live"):
        assert name not in modules, f"api.{name}: a tag reached the generator unrespelled"


def test_has_everything_the_smaller_packages_have():
    # Same module names too, so switching to this package is an import change.
    # The manifests are committed, so this runs without generating the others.
    modules = load_api_modules()
    for other in ("api", "live"):
        for name in manifest_modules(os.path.join(PACKAGE_DIR, "..", other, "test", "sdk_manifest.json")):
            assert name in modules, f"sdk/python/{other} has api.{name}, so {PACKAGE} should too"


def test_import_gives_no_deprecation_notice():
    # 0.6.1 was published as a final release that warned on import.
    result = subprocess.run(
        [sys.executable, "-W", "error", "-c", f"import {PACKAGE}"],
        cwd=PACKAGE_DIR,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr.strip().splitlines()[-1:]


def test_installs_only_its_own_import_package():
    # The package must not install anything under another import name: that folder
    # could belong to one of the smaller packages, and writing into it breaks
    # programs that use both in the same environment.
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
        ("Every platform is present", test_every_platform_present),
        ("Has everything the smaller packages have", test_has_everything_the_smaller_packages_have),
        ("Import gives no deprecation notice", test_import_gives_no_deprecation_notice),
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
