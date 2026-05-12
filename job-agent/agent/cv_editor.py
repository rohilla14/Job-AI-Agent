import os
from pathlib import Path
from typing import Any, Dict

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CV_PATH = REPO_ROOT / "data" / "cv.txt"


def get_default_cv_path() -> Path:
    return DEFAULT_CV_PATH


def read_cv_text(cv_path: str | None = None) -> str:
    path = Path(cv_path) if cv_path else get_default_cv_path()
    if not path.exists():
        raise FileNotFoundError(f"CV file not found: {path}")
    return path.read_text(encoding="utf-8")


def parse_cv_text(cv_text: str) -> Dict[str, Any]:
    lines = [line.strip() for line in cv_text.splitlines() if line.strip()]
    result: Dict[str, Any] = {
        "raw_text": cv_text,
        "summary_lines": [],
        "skills": [],
        "experience": [],
        "targets": [],
    }

    current_section = "summary"

    for line in lines:
        lower = line.lower()
        if lower.startswith("skills:"):
            current_section = "skills"
            skills_text = line.split(":", 1)[1].strip()
            result["skills"] = [skill.strip() for skill in skills_text.split(",") if skill.strip()]
            continue
        if lower.startswith("experience") or lower.startswith("work experience"):
            current_section = "experience"
            continue
        if lower.startswith("target") or lower.startswith("objective") or lower.startswith("seeking"):
            current_section = "targets"
            continue

        if current_section == "skills":
            result["skills"].extend([skill.strip() for skill in line.split(",") if skill.strip()])
        elif current_section == "experience":
            result["experience"].append(line)
        elif current_section == "targets":
            result["targets"].append(line)
        else:
            result["summary_lines"].append(line)

    return result


def build_candidate_profile(cv_text: str) -> Dict[str, Any]:
    parsed = parse_cv_text(cv_text)
    summary = " ".join(parsed["summary_lines"]) if parsed["summary_lines"] else cv_text[:500]
    return {
        "summary": summary,
        "skills": parsed["skills"],
        "experience": parsed["experience"],
        "targets": parsed["targets"],
        "raw_text": parsed["raw_text"],
    }
