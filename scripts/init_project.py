#!/usr/bin/env python3
"""Initialize research-project-manager files in a project directory."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = SKILL_ROOT / "templates"

REQUIRED_FILES = [
    "PROJECT_CONFIG.md",
    "PROJECT_NAVIGATION.md",
    "PROJECT_TREE.md",
    "PROJECT_STATUS.md",
    "TASK_BOARD.md",
    "ROADMAP.md",
    "AGENT_REGISTRY.md",
    "DECISION_LOG.md",
    "LESSONS_LEARNED.md",
]

PROFILE_FILES = {
    "minimal": [],
    "standard": [
        "RESEARCH_BRIEF.md",
        "EXPERIMENT_PLAN.md",
    ],
    "ai-paper": [
        "RESEARCH_BRIEF.md",
        "LITERATURE_REVIEW.md",
        "EXPERIMENT_PLAN.md",
        "EXPERIMENT_LOG.md",
        "PAPER_PLAN.md",
    ],
    "literature": [
        "RESEARCH_BRIEF.md",
        "LITERATURE_REVIEW.md",
    ],
    "experiments": [
        "RESEARCH_BRIEF.md",
        "EXPERIMENT_PLAN.md",
        "EXPERIMENT_LOG.md",
    ],
    "paper": [
        "RESEARCH_BRIEF.md",
        "LITERATURE_REVIEW.md",
        "PAPER_PLAN.md",
    ],
}

DIRECTORY_PROFILES = {
    "minimal": [
        "reports",
    ],
    "standard": [
        "reports",
        "literature",
        "experiments",
        "results",
    ],
    "ai-paper": [
        "reports",
        "literature",
        "data",
        "src",
        "configs",
        "experiments",
        "results",
        "figures",
        "manuscript",
    ],
    "literature": [
        "reports",
        "literature",
        "references",
        "notes",
    ],
    "experiments": [
        "reports",
        "data",
        "configs",
        "experiments",
        "runs",
        "results",
    ],
    "paper": [
        "reports",
        "literature",
        "figures",
        "manuscript",
        "submission",
        "revision",
    ],
    "benchmark": [
        "reports",
        "datasets",
        "baselines",
        "configs",
        "runs",
        "metrics",
        "analysis",
        "results",
    ],
    "software-method": [
        "reports",
        "docs",
        "src",
        "tests",
        "configs",
        "experiments",
        "results",
        "examples",
    ],
}


def copy_template(name: str, target_dir: Path, overwrite: bool) -> str:
    source = TEMPLATE_DIR / name
    target = target_dir / name
    existed_before = target.exists()

    if not source.exists():
        raise FileNotFoundError(f"Missing template: {source}")

    if target.exists() and not overwrite:
        return f"skipped existing {target.name}"

    shutil.copyfile(source, target)
    return f"updated {target.name}" if existed_before else f"created {target.name}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Initialize research project management files from bundled templates."
    )
    parser.add_argument(
        "--target",
        required=True,
        help="Project directory to initialize.",
    )
    parser.add_argument(
        "--management-dir",
        default=".",
        help=(
            "Directory under the project root for management files. "
            "Use 'management' for layered projects that also use a memory/ directory. "
            "Default: project root."
        ),
    )
    parser.add_argument(
        "--profile",
        choices=sorted(PROFILE_FILES.keys()),
        default="standard",
        help="Lifecycle template set to create. Default: standard.",
    )
    parser.add_argument(
        "--include-parallel-plan",
        action="store_true",
        help="Also create PARALLEL_WORK_PLAN.md.",
    )
    parser.add_argument(
        "--create-directories",
        action="store_true",
        help="Create the directory structure for the selected structure profile.",
    )
    parser.add_argument(
        "--structure-profile",
        choices=sorted(DIRECTORY_PROFILES.keys()),
        help="Directory structure profile. Defaults to --profile when supported, otherwise standard.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite existing project management files.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print planned changes without creating files.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    target_dir = Path(args.target).expanduser().resolve()
    management_dir = (target_dir / args.management_dir).resolve()

    files = list(REQUIRED_FILES)
    files.extend(PROFILE_FILES[args.profile])
    if args.include_parallel_plan:
        files.append("PARALLEL_WORK_PLAN.md")
    if args.create_directories:
        files.append("PROJECT_STRUCTURE.md")

    unique_files = list(dict.fromkeys(files))
    structure_profile = args.structure_profile or (
        args.profile if args.profile in DIRECTORY_PROFILES else "standard"
    )
    directories = DIRECTORY_PROFILES[structure_profile] if args.create_directories else ["reports"]

    print(f"Target: {target_dir}")
    print(f"Profile: {args.profile}")
    if args.create_directories:
        print(f"Structure profile: {structure_profile}")

    if args.dry_run:
        for name in unique_files:
            target = management_dir / name
            action = "overwrite" if target.exists() and args.overwrite else "create"
            if target.exists() and not args.overwrite:
                action = "skip"
            print(f"{action}: {target}")
        for directory in directories:
            print(f"ensure directory: {target_dir / directory}")
        return 0

    target_dir.mkdir(parents=True, exist_ok=True)
    management_dir.mkdir(parents=True, exist_ok=True)
    for directory in directories:
        (target_dir / directory).mkdir(exist_ok=True)

    for name in unique_files:
        print(copy_template(name, management_dir, args.overwrite))

    for directory in directories:
        print(f"ensured {directory}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
