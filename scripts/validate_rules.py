from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]

LOCATIONS = {
    "Sigma": {
        "directory": ROOT / "detections" / "sigma",
        "extensions": (".yml", ".yaml"),
        "expected_extension": ".yml",
    },
    "Splunk SPL": {
        "directory": ROOT / "detections" / "splunk",
        "extensions": (".spl",),
        "expected_extension": ".spl",
    },
    "Sentinel KQL": {
        "directory": ROOT / "detections" / "sentinel-kql",
        "extensions": (".kql",),
        "expected_extension": ".kql",
    },
    "Documentation": {
        "directory": ROOT / "docs" / "detections",
        "extensions": (".md",),
        "expected_extension": ".md",
    },
}

DOCS_EXCLUDE = {"README.md"}


def collect_slugs(config):
    directory = config["directory"]
    extensions = config["extensions"]
    excluded = DOCS_EXCLUDE if directory.name == "detections" and directory.parent.name == "docs" else set()

    if not directory.exists():
        return set(), [f"Missing directory: {directory.relative_to(ROOT)}"]

    slugs = {
        path.stem
        for path in directory.iterdir()
        if path.is_file()
        and path.suffix.lower() in extensions
        and path.name not in excluded
    }
    return slugs, []


def expected_path(slug, config):
    directory = config["directory"].relative_to(ROOT)
    extension = config["expected_extension"]
    return f"{directory / (slug + extension)}"


def main():
    slugs_by_platform = {}
    errors = []

    for platform, config in LOCATIONS.items():
        slugs, platform_errors = collect_slugs(config)
        slugs_by_platform[platform] = slugs
        errors.extend(platform_errors)

    all_slugs = sorted(set().union(*slugs_by_platform.values()))

    if not all_slugs:
        errors.append("No detection files found in the expected detection folders.")

    for slug in all_slugs:
        missing = [
            expected_path(slug, LOCATIONS[platform])
            for platform, slugs in slugs_by_platform.items()
            if slug not in slugs
        ]
        if missing:
            errors.append(f"Detection '{slug}' is missing: {', '.join(missing)}")

    if errors:
        print("Detection validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Detection validation passed: {len(all_slugs)} detections have complete coverage.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
