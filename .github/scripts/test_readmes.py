"""Guard the READMEs of the SDKs.

TypeScript and Python each publish three packages:

                      npm                         PyPI
  everything          @eulerstream/euler-api-sdk  EulerApiSdk
  TikTok, no LIVE     tiktok-api-sdk              TikTokApiSdk
  TikTok LIVE only    tiktok-live-api-sdk         TikTokLiveApiSdk

Their READMEs are what the registries show, so each must name its own package,
show its own client, avoid the deprecated names in examples, point to the other
packages, and never show a call that the package does not contain.

Go publishes two modules, the full SDK (sdk/go/euler) and TikTok LIVE only
(sdk/go). C# and Java publish the full SDK alone. Every full SDK's README has a
subsection for each platform.

The Python READMEs are Jinja templates rendered by the generator; the two
placeholders they use are filled in from the package's sdk.json before
checking.

Run with: python3 -m unittest discover -s .github/scripts -p 'test_readmes.py' -v
"""

import json
import os
import re
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

sys.path.insert(0, HERE)

import filter_spec  # noqa: E402

UNOFFICIAL = (
    "Unofficial: this project is not affiliated with, endorsed by, or connected to "
    "TikTok or ByteDance."
)
UNOFFICIAL_ALL_PLATFORMS = (
    "Unofficial: this project is not affiliated with, endorsed by, or connected to "
    "TikTok, ByteDance, Kick, Twitch, YouTube, Shopee, eBay or Whatnot."
)

# Calls and client groups that exist only in the full package, plus the gift
# catalog, which needs a paid plan and so must not lead a quick start.
NOT_IN_LIVE = [
    "tikTokUsers",
    "tik_tok_users",
    "tikTokVideos",
    "client.signing",
    "client.captchas",
    "client.general",
    "tikTokOAuth",
    "tik_tok_oauth",
    "client.analytics",
    "listWebcastGifts",
    "list_webcast_gifts",
]

DEPRECATED_IN_CODE = ["EulerStreamApiClient"]

READMES = {
    "typescript-euler": {
        "path": "sdk/typescript/euler/README.md",
        "typescript_sdk_json": "sdk/typescript/euler/sdk.json",
        "live": False,
        "heading": "# Euler Stream API SDK for Node.js & TypeScript",
        "install": "npm install @eulerstream/euler-api-sdk",
        "client": "EulerApiSdk",
        "other_packages": ["npmjs.com/package/tiktok-api-sdk", "npmjs.com/package/tiktok-live-api-sdk"],
        "unofficial": UNOFFICIAL_ALL_PLATFORMS,
    },
    "typescript-live": {
        "path": "sdk/typescript/live/README.md",
        "typescript_sdk_json": "sdk/typescript/live/sdk.json",
        "live": True,
        "heading": "# TikTok LIVE API SDK for Node.js & TypeScript",
        "install": "npm install tiktok-live-api-sdk",
        "client": "TikTokLiveApiSdk",
        "other_packages": ["npmjs.com/package/@eulerstream/euler-api-sdk", "npmjs.com/package/tiktok-api-sdk"],
        "migration_heading": "## Migrating from 0.8 or earlier",
    },
    "typescript-api": {
        "path": "sdk/typescript/api/README.md",
        "typescript_sdk_json": "sdk/typescript/api/sdk.json",
        "live": False,
        "heading": "# TikTok API SDK for Node.js & TypeScript",
        "install": "npm install tiktok-api-sdk",
        "client": "TikTokApiSdk",
        "other_packages": ["npmjs.com/package/@eulerstream/euler-api-sdk", "npmjs.com/package/tiktok-live-api-sdk"],
    },
    "python-euler": {
        "path": "sdk/python/euler/templates/README.md.jinja",
        "sdk_json": "sdk/python/euler/sdk.json",
        "live": False,
        "heading": "# Euler Stream API SDK for Python",
        "install": "pip install EulerApiSdk",
        "client": "EulerApiSdk",
        "other_packages": ["pypi.org/project/TikTokApiSdk/", "pypi.org/project/TikTokLiveApiSdk/"],
        "unofficial": UNOFFICIAL_ALL_PLATFORMS,
    },
    "python-live": {
        "path": "sdk/python/live/templates/README.md.jinja",
        "sdk_json": "sdk/python/live/sdk.json",
        "live": True,
        "heading": "# TikTok LIVE API SDK for Python",
        "install": "pip install TikTokLiveApiSdk",
        "client": "TikTokLiveApiSdk",
        "other_packages": ["pypi.org/project/EulerApiSdk/", "pypi.org/project/TikTokApiSdk/"],
    },
    "python-api": {
        "path": "sdk/python/api/templates/README.md.jinja",
        "sdk_json": "sdk/python/api/sdk.json",
        "live": False,
        "heading": "# TikTok API SDK for Python",
        "install": "pip install TikTokApiSdk",
        "client": "TikTokApiSdk",
        "other_packages": ["pypi.org/project/EulerApiSdk/", "pypi.org/project/TikTokLiveApiSdk/"],
    },
}

# READMEs that link to the TypeScript and Python packages from elsewhere.
CROSS_LINKING = [
    "README.md",
    "sdk/csharp/README.md",
    "sdk/java/README.md",
]


def read(relative_path):
    with open(os.path.join(REPO, relative_path), encoding="utf-8") as fh:
        return fh.read()


def load(spec):
    """The README text, with the Jinja placeholders of a Python template filled in."""
    text = read(spec["path"])
    if "sdk_json" in spec:
        sdk = json.loads(read(spec["sdk_json"]))
        text = text.replace("{{ project_name }}", sdk["projectName"])
        text = text.replace("{{ package_name }}", sdk["packageName"])
    return text


def code_blocks(text):
    """The contents of every triple-backtick fence, joined."""
    return "\n".join(re.findall(r"```[^\n]*\n(.*?)```", text, flags=re.DOTALL))


class ReadmeTests(unittest.TestCase):
    def check_each(self, check):
        """Run check(spec, text) against every README, each as its own sub-test."""
        for name, spec in READMES.items():
            with self.subTest(readme=name):
                check(spec, load(spec))

    def test_no_unrendered_placeholders(self):
        self.check_each(lambda spec, text: self.assertNotIn("{{", text))

    def test_unofficial_line(self):
        self.check_each(
            lambda spec, text: self.assertIn(spec.get("unofficial", UNOFFICIAL), text)
        )

    def test_first_heading(self):
        def check(spec, text):
            headings = [line for line in text.splitlines() if line.startswith("# ")]
            self.assertEqual(headings[0], spec["heading"])

        self.check_each(check)

    def test_install_line(self):
        self.check_each(lambda spec, text: self.assertIn(spec["install"], code_blocks(text)))

    def test_examples_use_the_current_name(self):
        self.check_each(lambda spec, text: self.assertIn(spec["client"], code_blocks(text)))

    def test_examples_avoid_deprecated_names(self):
        def check(spec, text):
            code = code_blocks(text)
            for deprecated in DEPRECATED_IN_CODE:
                self.assertNotIn(deprecated, code)

        self.check_each(check)

    def test_live_readmes_show_nothing_the_live_package_lacks(self):
        def check(spec, text):
            if not spec["live"]:
                return
            for missing in NOT_IN_LIVE:
                self.assertNotIn(missing, text)

        self.check_each(check)

    def test_points_to_the_other_packages(self):
        def check(spec, text):
            for other in spec["other_packages"]:
                self.assertIn(other, text)

        self.check_each(check)

    def test_migration_section(self):
        def check(spec, text):
            if "migration_heading" in spec:
                self.assertIn(spec["migration_heading"], text.splitlines())

        self.check_each(check)


def snippet_groups(config_path):
    """{tag: name} from the apiClassMap of a docs snippet config."""
    section = re.search(r"^apiClassMap:\n((?:  .+\n)+)", read(config_path), flags=re.MULTILINE).group(1)
    return {
        tag.strip().strip('"'): name.strip()
        for tag, name in (line.rsplit(":", 1) for line in section.splitlines())
    }


def python_name(name):
    """A tag or operationId as openapi-python-client spells it: split at capitals."""
    words = re.findall(r"[A-Z]+(?=[A-Z][a-z]|\b|\d)|[A-Z]?[a-z]+|\d+", name)
    return "_".join(word.lower() for word in words)


def python_surface(rules=None):
    """{api module: {function, ...}} of a Python package, from the committed spec."""
    respelled = json.loads(read("sdk/python/common/tag_names.json"))
    surface = {}
    for item in json.loads(read("spec/openapi.json"))["paths"].values():
        for operation in item.values():
            if not isinstance(operation, dict) or not operation.get("tags"):
                continue
            tag = operation["tags"][0]
            if rules is None or filter_spec.matches(tag, rules):
                module = python_name(respelled.get(tag, tag))
                surface.setdefault(module, set()).add(python_name(operation["operationId"]))
    return surface


def typescript_surface(rules=None):
    """{client property: {method, ...}} of a TypeScript package, from the committed spec.

    Worked out the way the generator and render-template.ts do it, so it needs
    no generated code. `rules` are the package's entry in spec/packages.json.
    """
    overrides = json.loads(read("sdk/typescript/common/overrides.json"))
    spec = json.loads(read("spec/openapi.json"))
    surface = {}
    for item in spec["paths"].values():
        for operation in item.values():
            if not isinstance(operation, dict) or not operation.get("tags"):
                continue
            tag = operation["tags"][0]
            if rules is not None and not filter_spec.matches(tag, rules):
                continue
            name = "".join(word[0].upper() + word[1:] for word in tag.split())
            plain = name.replace("LIVE", "Live")
            prop = overrides.get(f"{name}Api", plain[0].lower() + plain[1:])
            method = operation["operationId"]
            surface.setdefault(prop, set()).add(method[0].lower() + method[1:])
    return surface


class TypeScriptSurfaceTests(unittest.TestCase):
    """What the TypeScript READMEs and docs snippets call must exist."""

    def test_readmes_name_only_what_their_package_has(self):
        packages = json.loads(read("spec/packages.json"))
        for name, spec in READMES.items():
            if "typescript_sdk_json" not in spec:
                continue
            package = json.loads(read(spec["typescript_sdk_json"])).get("specPackage")
            surface = typescript_surface(packages[package] if package else None)
            text = load(spec)
            with self.subTest(readme=name):
                for prop in re.findall(r"\bclient\.(\w+)", text):
                    self.assertIn(prop, surface)
                for prop, method in re.findall(r"\bclient\.(\w+)\.(\w+)\(", text):
                    self.assertIn(method, surface[prop])
                # Table rows: | ... | `client.x` | `methodA`, `methodB` |
                for line in text.splitlines():
                    props = re.findall(r"`client\.(\w+)`", line)
                    methods = set().union(*(surface[prop] for prop in props))
                    for method in re.findall(r"`([a-z]+[A-Z]\w+)`", line) if props else []:
                        self.assertIn(method, methods, line)

    def test_full_readme_names_every_group(self):
        text = load(READMES["typescript-euler"])
        for prop in typescript_surface():
            with self.subTest(group=prop):
                self.assertIn(f"`client.{prop}`", text)

    def test_docs_snippets_use_the_real_property_names(self):
        mapped = snippet_groups("sdk-examples/configs/typescript.config.yml")
        surface = typescript_surface()
        spec = json.loads(read("spec/openapi.json"))
        for item in spec["paths"].values():
            for operation in item.values():
                if not isinstance(operation, dict):
                    continue
                tag, method = operation["tags"][0], operation["operationId"]
                with self.subTest(operation=method, tag=tag):
                    self.assertIn(tag, mapped)
                    self.assertIn(method[0].lower() + method[1:], surface[mapped[tag]])


class PythonSurfaceTests(unittest.TestCase):
    """What the Python READMEs and docs snippets import must exist."""

    def surface_of(self, spec):
        packages = json.loads(read("spec/packages.json"))
        package = json.loads(read(spec["sdk_json"])).get("specPackage")
        return python_surface(packages[package] if package else None)

    def test_derived_names_match_the_generated_code(self):
        # python_name() copies the generator's rule; this catches a drift.
        manifest = json.loads(read("sdk/python/euler/test/sdk_manifest.json"))
        self.assertEqual(sorted(python_surface()), sorted(manifest["api_modules"]))

    def test_readmes_name_only_what_their_package_has(self):
        for name, spec in READMES.items():
            if "sdk_json" not in spec:
                continue
            surface = self.surface_of(spec)
            text = load(spec)
            with self.subTest(readme=name):
                for module in re.findall(r"`api\.(\w+)`", text):
                    self.assertIn(module, surface)
                for package, module, functions in re.findall(r"from (\w+)\.api\.(\w+) import (.+)", text):
                    self.assertEqual(package, spec["client"])
                    self.assertIn(module, surface)
                    for function in functions.split(","):
                        self.assertIn(function.strip(), surface[module])
                # Table rows: | ... | `api.x` | `function_a`, `function_b` |
                for line in text.splitlines():
                    modules = re.findall(r"`api\.(\w+)`", line)
                    functions = set().union(*(surface[module] for module in modules))
                    for function in re.findall(r"`([a-z]+(?:_[a-z]+)+)`", line) if modules else []:
                        self.assertIn(function, functions, line)

    def test_full_readme_names_every_group(self):
        text = load(READMES["python-euler"])
        for module in python_surface():
            with self.subTest(group=module):
                self.assertIn(f"`api.{module}`", text)

    def test_docs_snippets_use_the_real_module_names(self):
        mapped = snippet_groups("sdk-examples/configs/python.config.yml")
        surface = python_surface()
        for item in json.loads(read("spec/openapi.json"))["paths"].values():
            for operation in item.values():
                if not isinstance(operation, dict):
                    continue
                tag, function = operation["tags"][0], python_name(operation["operationId"])
                with self.subTest(operation=function, tag=tag):
                    self.assertIn(tag, mapped)
                    self.assertIn(function, surface[mapped[tag]])


def wrapper_surface(language, rules=None):
    """{client member: {method, ...}} of the C#, Java or Go client, from the committed spec."""
    overrides = json.loads(read(f"sdk/{'go/common' if language == 'go' else language}/overrides.json"))
    surface = {}
    for item in json.loads(read("spec/openapi.json"))["paths"].values():
        for operation in item.values():
            if not isinstance(operation, dict) or not operation.get("tags"):
                continue
            tag, method = operation["tags"][0], operation["operationId"]
            if rules is not None and not filter_spec.matches(tag, rules):
                continue
            name = "".join(word[0].upper() + word[1:] for word in tag.split())
            plain = name.replace("LIVE", "Live")
            if language == "java":
                plain = plain.replace("API", "Api")
                member = overrides.get(f"{plain}Api", plain[0].lower() + plain[1:])
                method = method[0].lower() + method[1:]
            elif language == "csharp":
                member = overrides.get(f"{name}Api", plain)
                method = f"{method}Async"
            else:
                member = overrides.get(f"{name}API", plain)
            surface.setdefault(member, set()).add(method)
    return surface


WRAPPER_READMES = {
    "csharp": {"path": "sdk/csharp/README.md", "language": "csharp"},
    "java": {"path": "sdk/java/README.md", "language": "java"},
    "go-euler": {"path": "sdk/go/euler/README.md", "language": "go"},
    "go-live": {"path": "sdk/go/README.md", "language": "go", "package": "live"},
}

# Members of the client wrappers that are not API groups.
NOT_GROUPS = {"Raw", "getApiClient"}


class WrapperSurfaceTests(unittest.TestCase):
    """What the C#, Java and Go READMEs and docs snippets call must exist."""

    def test_readmes_name_only_what_their_package_has(self):
        packages = json.loads(read("spec/packages.json"))
        for name, spec in WRAPPER_READMES.items():
            surface = wrapper_surface(spec["language"], packages[spec["package"]] if "package" in spec else None)
            text = read(spec["path"])
            with self.subTest(readme=name):
                for member in re.findall(r"\bclient\.(\w+)", text):
                    if member not in NOT_GROUPS:
                        self.assertIn(member, surface)
                for member, method in re.findall(r"\bclient\.(\w+)(?:\(\))?\.(\w+)\(", text):
                    self.assertIn(method, surface[member])

    def test_method_tables_name_real_methods(self):
        for name, spec in WRAPPER_READMES.items():
            methods = set().union(*wrapper_surface(spec["language"]).values())
            with self.subTest(readme=name):
                for method in re.findall(r"^\| `([Rr]etrieve\w+)` \|", read(spec["path"]), flags=re.MULTILINE):
                    self.assertIn(method, methods)

    def test_full_readmes_name_every_group(self):
        for name, spec in WRAPPER_READMES.items():
            if "package" in spec:
                continue
            text = read(spec["path"])
            for member in wrapper_surface(spec["language"]):
                with self.subTest(readme=name, group=member):
                    self.assertRegex(text, rf"`client\.{member}(\(\))?`")

    def test_docs_snippets_use_the_real_names(self):
        for language in ("csharp", "java", "go"):
            mapped = snippet_groups(f"sdk-examples/configs/{language}.config.yml")
            surface = wrapper_surface(language)
            tags = {
                operation["tags"][0]
                for item in json.loads(read("spec/openapi.json"))["paths"].values()
                for operation in item.values()
                if isinstance(operation, dict)
            }
            with self.subTest(language=language):
                self.assertEqual(set(mapped), tags)
                self.assertEqual(set(mapped.values()), set(surface))


class RepositoryNameTests(unittest.TestCase):
    """Links and package metadata name the repository as it is called now.

    npm refuses a provenance publish whose package.json names another repository,
    and GitHub's redirect from an old name does not change that. The old name
    TikTok-Live-Api stays only where it is a Go import path.
    """

    def tracked_text(self):
        listed = subprocess.run(["git", "ls-files"], cwd=REPO, capture_output=True, text=True, check=True)
        for path in listed.stdout.splitlines():
            if os.path.basename(path) == "test_readmes.py" or not os.path.isfile(os.path.join(REPO, path)):
                continue
            try:
                yield path, read(path)
            except UnicodeDecodeError:
                continue

    def test_no_earlier_repository_name(self):
        for path, text in self.tracked_text():
            with self.subTest(file=path):
                self.assertNotIn("EulerStream/TikTok-Api-Sdk", text)
                self.assertNotRegex(text, r"EulerStream/TikTok-Live-Api(?!/sdk/go)")

    def test_npm_packages_name_this_repository(self):
        for package in ("euler", "api", "live"):
            manifest = json.loads(read(f"sdk/typescript/{package}/package.json"))
            with self.subTest(package=package):
                self.assertEqual(
                    manifest["repository"]["url"], "git+https://github.com/EulerStream/Euler-Api-Sdk.git"
                )


class RootReadmeTests(unittest.TestCase):
    def test_routes_exist_in_the_spec(self):
        paths = json.loads(read("spec/openapi.json"))["paths"]
        routes = re.findall(r"`GET (/[^`]+)`", read("README.md"))
        self.assertTrue(routes)
        for route in routes:
            with self.subTest(route=route):
                self.assertIn("get", paths.get(route, {}))

    def test_every_other_platform_route_is_listed(self):
        text = read("README.md")
        for path, item in json.loads(read("spec/openapi.json"))["paths"].items():
            for operation in item.values():
                if not isinstance(operation, dict):
                    continue
                tag = operation["tags"][0]
                if tag.endswith(" LIVE") and not tag.startswith("TikTok"):
                    with self.subTest(route=path):
                        self.assertIn(f"`GET {path}`", text)


class PlatformSectionTests(unittest.TestCase):
    """The repository README and every full SDK's cover every platform, each in a
    subsection of its own."""

    FULL_READMES = [
        "README.md",
        "sdk/typescript/euler/README.md",
        "sdk/python/euler/templates/README.md.jinja",
        "sdk/csharp/README.md",
        "sdk/java/README.md",
        "sdk/go/euler/README.md",
    ]

    def test_a_subsection_per_platform(self):
        tags = {
            operation["tags"][0]
            for item in json.loads(read("spec/openapi.json"))["paths"].values()
            for operation in item.values()
            if isinstance(operation, dict)
        }
        # "Kick LIVE" and so on: a platform added to the spec needs a subsection.
        platforms = {tag for tag in tags if tag.endswith(" LIVE")}
        self.assertIn("Kick LIVE", platforms)
        for path in self.FULL_READMES:
            lines = read(path).splitlines()
            for platform in sorted(platforms) + ["TikTok"]:
                with self.subTest(readme=path, platform=platform):
                    self.assertIn(f"### {platform} API", lines)

    def test_unofficial_line_names_every_platform(self):
        for path in self.FULL_READMES:
            with self.subTest(readme=path):
                self.assertIn(UNOFFICIAL_ALL_PLATFORMS, read(path))


class OAuthGroupNameTests(unittest.TestCase):
    """The READMEs that name the OAuth group must name it as the committed spec builds it.

    The server renamed the tag "TikTok General" to "TikTok OAuth". The generated
    names follow the tag, so the day spec/openapi.json carries the new tag these
    two lines have to change with it, and this test fails until they do.
    """

    NAMED_IN = {
        "sdk/java/README.md": {"TikTok General": "client.general()", "TikTok OAuth": "client.tikTokOAuth()"},
        "sdk/python/api/templates/README.md.jinja": {"TikTok General": "api.tik_tok_general", "TikTok OAuth": "api.tik_tok_oauth"},
    }

    def spec_tag(self):
        spec = json.loads(read("spec/openapi.json"))
        tags = {
            tag
            for item in spec["paths"].values()
            for operation in item.values()
            if isinstance(operation, dict)
            for tag in operation.get("tags", [])
        }
        present = [tag for tag in ("TikTok General", "TikTok OAuth") if tag in tags]
        self.assertEqual(len(present), 1, f"expected exactly one OAuth tag in the spec, found {present}")
        return present[0]

    def test_readmes_name_the_group_the_spec_builds(self):
        current = self.spec_tag()
        for path, names in self.NAMED_IN.items():
            with self.subTest(readme=path):
                text = read(path)
                for tag, accessor in names.items():
                    if tag == current:
                        self.assertIn(accessor, text)
                    else:
                        self.assertNotIn(accessor, text)


class CrossLinkTests(unittest.TestCase):
    def test_every_package_is_listed(self):
        for path in CROSS_LINKING:
            with self.subTest(readme=path):
                text = read(path)
                for url in (
                    "npmjs.com/package/@eulerstream/euler-api-sdk",
                    "npmjs.com/package/tiktok-api-sdk",
                    "npmjs.com/package/tiktok-live-api-sdk",
                    "pypi.org/project/EulerApiSdk",
                    "pypi.org/project/TikTokApiSdk",
                    "pypi.org/project/TikTokLiveApiSdk",
                ):
                    self.assertIn(url, text)


if __name__ == "__main__":
    unittest.main()
