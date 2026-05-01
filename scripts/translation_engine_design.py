"""SentinelForge Translation Engine MVP design scaffold.

This script does not convert Sigma rules yet. It documents the planned
architecture in executable form so future work has a small, reviewable
starting point.
"""

from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Backend:
    name: str
    target_folder: Path
    status: str
    notes: str


@dataclass(frozen=True)
class FieldMapping:
    sigma: str
    splunk: str
    sentinel_kql: str
    elastic: str
    notes: str


BACKENDS = (
    Backend(
        name="Splunk SPL",
        target_folder=ROOT / "detections" / "splunk",
        status="manual-reviewed target exists",
        notes="Field extraction depends on Windows sourcetype and parsing.",
    ),
    Backend(
        name="Microsoft Sentinel KQL",
        target_folder=ROOT / "detections" / "sentinel-kql",
        status="manual-reviewed target exists",
        notes="Current queries assume WindowsEvent with EventData fields.",
    ),
    Backend(
        name="Elastic",
        target_folder=ROOT / "detections" / "elastic",
        status="planned target",
        notes="Elastic/ECS mappings need review before output is generated.",
    ),
)


FIELD_MAPPINGS = (
    FieldMapping("EventID", "EventCode", "EventID", "event.code", "Windows event identifier."),
    FieldMapping("Image", "Image or NewProcessName", "EventData.Image or EventData.NewProcessName", "process.executable", "Process image path."),
    FieldMapping("CommandLine", "CommandLine", "EventData.CommandLine", "process.command_line", "Process command line."),
    FieldMapping("ParentImage", "ParentImage", "EventData.ParentImage", "process.parent.executable", "Parent process image."),
    FieldMapping("TargetUserName", "TargetUserName", "EventData.TargetUserName", "user.name", "Target account name."),
    FieldMapping("IpAddress", "IpAddress", "EventData.IpAddress", "source.ip", "Source IP address."),
    FieldMapping("TaskContent", "TaskContent", "EventData.TaskContent", "custom/task content", "Usually backend-specific."),
)


SUPPORTED_MVP_OPERATORS = (
    "equals",
    "contains",
    "endswith",
    "list-or",
    "simple and/or/not conditions",
)


UNSUPPORTED_MVP_FEATURES = (
    "correlation rules",
    "complex nested conditions",
    "backend-specific optimizations",
    "automatic overwrite of reviewed detections",
)


def print_section(title: str) -> None:
    print(f"\n{title}")
    print("-" * len(title))


def main() -> int:
    print("SentinelForge Translation Engine MVP scaffold")
    print("Status: design only; no Sigma conversion is performed.")

    print_section("Source")
    print(f"Sigma rules: {ROOT / 'detections' / 'sigma'}")

    print_section("Targets")
    for backend in BACKENDS:
        print(f"- {backend.name}: {backend.target_folder.relative_to(ROOT)}")
        print(f"  status: {backend.status}")
        print(f"  note: {backend.notes}")

    print_section("Field Mapping Examples")
    for mapping in FIELD_MAPPINGS:
        print(f"- {mapping.sigma}")
        print(f"  Splunk: {mapping.splunk}")
        print(f"  Sentinel KQL: {mapping.sentinel_kql}")
        print(f"  Elastic: {mapping.elastic}")
        print(f"  Note: {mapping.notes}")

    print_section("Supported MVP Operators")
    for operator in SUPPORTED_MVP_OPERATORS:
        print(f"- {operator}")

    print_section("Unsupported MVP Features")
    for feature in UNSUPPORTED_MVP_FEATURES:
        print(f"- {feature}")

    print_section("Recommended First Rule")
    print("detections/sigma/powershell_encoded_command.yml")
    print("Reason: simple process creation logic with no correlation requirement.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
