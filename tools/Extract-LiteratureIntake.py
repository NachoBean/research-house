r"""Create a conservative first-pass catalog for PDFs in D:\JY_Research\Lit_Rev.

This script never edits the source archive. Outputs are local, private intake files.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

from pypdf import PdfReader


SOURCE = Path(r"D:\JY_Research\Lit_Rev")
OUTPUT = Path(__file__).resolve().parents[1] / "private-intake" / "generated"

QUESTION_RULES = {
    "How does behavior come together?": ["behavior", "action", "coordination", "dynamical", "self-organization", "motor"],
    "How do we perceive and attend?": ["attention", "visual", "perception", "eye movement", "scanpath", "pupil", "vigilance"],
    "How do we learn and adapt?": ["learning", "adaptation", "training", "plasticity", "feedback", "practice"],
    "How does variation reveal organization?": ["variability", "noise", "fluctuation", "fractal", "multifractal", "1/f", "nonergod"],
    "How do minds and bodies change over time?": ["development", "infant", "aging", "longitudinal", "a-not-b", "a-not-b"],
    "How do people coordinate with environments and one another?": ["ecological", "embodied", "interpersonal", "social", "environment", "affordance"],
    "How should we measure complex behavior?": ["method", "tutorial", "measurement", "analysis", "recurrence", "mfdfa", "signal detection", "kalman"],
}

PERSPECTIVE_RULES = {
    "dynamic systems": ["dynamic systems", "dynamical systems", "attractor", "self-organization", "a-not-b"],
    "complexity and fractal": ["fractal", "multifractal", "1/f", "power-law", "complexity matching", "nonergod"],
    "cognitive and information processing": ["working memory", "cognitive control", "mental workload", "executive", "decision"],
    "learning and adaptation": ["learning", "adaptation", "plasticity", "training", "habituation"],
    "ecological and embodied": ["ecological", "embodied", "affordance", "perception-action", "organism-environment"],
    "psychophysics and signal detection": ["psychophys", "signal detection", "sensitivity", "criterion", "sensory"],
    "neurophysiological": ["neural", "synaptic", "brain", "neuro", "physiolog", "vestibular"],
    "methods and measurement": ["method", "tutorial", "measurement", "recurrence quantification", "mfdfa", "kalman filter"],
}

TITLE_OVERRIDES = {
    "(Gilman, 1962).pdf": "On the Power Spectrum of Red Noise",
    "(Szendro, 2001).pdf": "Pink-noise behaviour of biosystems",
    "TimeSeries [2].pdf": "Time Series Analysis: Univariate and Multivariate Methods (2nd ed.)",
}

ROUTE_OVERRIDES = {
    "(Besson, 2012).pdf": ("How do we perceive and attend?", "cognitive and information processing"),
    "(Fulkerson, 2014).pdf": ("How do we perceive and attend?", "ecological and embodied"),
    "(Gilman, 1962).pdf": ("How does variation reveal organization?", "complexity and fractal"),
    "(Huang, 2023).pdf": ("How do we perceive and attend?", "neurophysiological"),
    "(Ninomlyia et al, 2024).pdf": ("How do we learn and adapt?", "cognitive and information processing"),
    "(STEVENS’ HANDBOOK EXP PSYCH).pdf": ("How should we measure complex behavior?", "methods and measurement"),
    "(Szendro, 2001).pdf": ("How does variation reveal organization?", "complexity and fractal"),
    "(Zhang, 2020).pdf": ("How do we perceive and attend?", "cognitive and information processing"),
    "2waystreet.pdf": ("How do we perceive and attend?", "cognitive and information processing"),
}


def matches(text: str, rules: dict[str, list[str]]) -> list[str]:
    return [label for label, terms in rules.items() if any(term in text for term in terms)]


def clean(value: object) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def first_nonempty_line(text: str) -> str:
    for line in text.splitlines():
        candidate = clean(line)
        if 15 <= len(candidate) <= 240 and not re.fullmatch(r"[\d\W]+", candidate):
            return candidate
    return ""


def primary_route(relative_path: str, title: str, sampled_text: str) -> tuple[str, str, str]:
    """Assign a provisional primary route without claiming a substantive analysis."""
    p = relative_path.lower()
    signal = f"{relative_path} {title} {sampled_text[:4000]}".lower()
    filename = Path(relative_path).name
    if filename in ROUTE_OVERRIDES:
        question, perspective = ROUTE_OVERRIDES[filename]
        return question, perspective, "manual-bibliographic-review"
    if "fractal_research" in p:
        if any(term in signal for term in ("tutorial", "method", "mfdfa", "recurrence quantification", "kalman")):
            return "How should we measure complex behavior?", "methods and measurement", "folder-plus-title"
        return "How does variation reveal organization?", "complexity and fractal", "folder"
    if "neuro_research" in p:
        return "How do we perceive and attend?", "neurophysiological", "folder"
    if "\\method\\" in p or p.startswith("method\\"):
        return "How should we measure complex behavior?", "methods and measurement", "folder"
    if "human_factors_research" in p:
        if "eye tracking" in signal:
            return "How do we perceive and attend?", "methods and measurement", "folder-plus-title"
        if any(term in signal for term in ("time series", "correlation", "dynamical", "variability")):
            return "How does variation reveal organization?", "complexity and fractal", "folder-plus-title"
        return "How do we learn and adapt?", "neurophysiological", "folder"
    if any(term in signal for term in ("a-not-b", "a not b", "thelen", "developmental")):
        return "How do minds and bodies change over time?", "dynamic systems", "title-text"
    if any(term in signal for term in ("signal detection", "macmillan", "decarlo", "psychometric", "criterion")):
        return "How should we measure complex behavior?", "psychophysics and signal detection", "title-text"
    if any(term in signal for term in ("pupil", "eye movement", "visual attention", "vigilance", "visual processing", "gaze")):
        return "How do we perceive and attend?", "cognitive and information processing", "title-text"
    if any(term in signal for term in ("fractal", "multifractal", "1/f", "noise", "nonergod")):
        return "How does variation reveal organization?", "complexity and fractal", "title-text"
    if any(term in signal for term in ("self-organization", "dynamical system", "interaction-dominant", "coordination")):
        return "How does behavior come together?", "dynamic systems", "title-text"
    if any(term in signal for term in ("embodied", "grounded cognition", "ecological", "affordance")):
        return "How do people coordinate with environments and one another?", "ecological and embodied", "title-text"
    if any(term in signal for term in ("learning", "training", "adaptation", "practice")):
        return "How do we learn and adapt?", "learning and adaptation", "title-text"
    return "How does behavior come together?", "unassigned-perspective", "provisional-default"


def extract_record(path: Path) -> dict[str, object]:
    record: dict[str, object] = {
        "source_path": str(path),
        "relative_path": str(path.relative_to(SOURCE)),
        "source_branch": path.relative_to(SOURCE).parts[0],
        "folder_researcher": path.parent.name if path.parent != SOURCE / path.relative_to(SOURCE).parts[0] else "",
        "filename": path.name,
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
        "pages": "",
        "pdf_title": "",
        "pdf_author": "",
        "title_hint": "",
        "doi": "",
        "text_chars_sampled": 0,
        "readability": "unreadable",
        "broad_questions": "",
        "perspectives": "",
        "primary_question": "",
        "primary_perspective": "",
        "routing_basis": "",
        "sampled_text": "",
        "review_status": "identified-not-analyzed",
        "private_destination": "question-and-perspective-backlog",
        "public_status": "private-review-required",
        "error": "",
    }
    try:
        reader = PdfReader(str(path), strict=False)
        record["pages"] = len(reader.pages)
        metadata = reader.metadata or {}
        record["pdf_title"] = clean(metadata.get("/Title", ""))
        record["pdf_author"] = clean(metadata.get("/Author", ""))
        samples: list[str] = []
        for page in reader.pages[:5]:
            try:
                samples.append(page.extract_text() or "")
            except Exception:
                continue
        text = "\n".join(samples)
        compact = clean(text)
        record["text_chars_sampled"] = len(compact)
        record["readability"] = "text-readable" if len(compact) >= 500 else ("limited-text" if compact else "image-or-unreadable")
        record["title_hint"] = TITLE_OVERRIDES.get(path.name) or record["pdf_title"] or first_nonempty_line(text) or path.stem
        doi_match = re.search(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", compact, flags=re.I)
        if doi_match:
            record["doi"] = doi_match.group(0).rstrip(".,;)")
        classify_text = f"{path} {record['pdf_title']} {record['pdf_author']} {compact[:20000]}".lower()
        record["broad_questions"] = " | ".join(matches(classify_text, QUESTION_RULES))
        record["perspectives"] = " | ".join(matches(classify_text, PERSPECTIVE_RULES))
        record["sampled_text"] = compact[:8000]
        question, perspective, basis = primary_route(record["relative_path"], str(record["title_hint"]), compact)
        record["primary_question"] = question
        record["primary_perspective"] = perspective
        record["routing_basis"] = basis
        if record["folder_researcher"]:
            record["private_destination"] = f"expert-library/{str(record['folder_researcher']).lower().replace('_', '-')}"
        if path.name == "Smith_Thelen_Titzer_McLin_1999_Task_Dynamics_A_Not_B.pdf":
            record["review_status"] = "pilot-analysis-complete"
            record["private_destination"] = "expert-library/esther-thelen/articles/1999-knowing-in-the-context-of-acting.md"
    except Exception as exc:
        record["error"] = clean(exc)
        record["title_hint"] = path.stem
    return record


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    records = [extract_record(path) for path in sorted(SOURCE.rglob("*.pdf"))]
    fields = list(records[0].keys()) if records else []
    with (OUTPUT / "jy-literature-catalog.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)
    with (OUTPUT / "jy-literature-extraction.jsonl").open("w", encoding="utf-8") as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")
    routing_path = OUTPUT.parent / "jy-literature-routing.md"
    question_order = list(QUESTION_RULES)
    with routing_path.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write("# JY Research Literature Routing\n\n")
        stream.write("_Generated from a read-only inspection of `D:\\JY_Research\\Lit_Rev`. "
                     "Routing is provisional until full article analysis._\n\n")
        stream.write("## Status key\n\n")
        stream.write("- **Identified** means bibliographic and first-pages inspection only.\n")
        stream.write("- **Analyzed** requires full review of design, sample, measures, analyses, findings, limitations, and lawful access.\n")
        stream.write("- No source PDF is copied or publicly redistributed by this catalog.\n\n")
        for question in question_order:
            group = [record for record in records if record["primary_question"] == question]
            if not group:
                continue
            stream.write(f"## {question}\n\n")
            stream.write("| Title or identifying label | Researcher folder | Primary perspective | Pages | DOI | Intake status |\n")
            stream.write("|---|---|---|---:|---|---|\n")
            for record in sorted(group, key=lambda item: (str(item["primary_perspective"]), str(item["title_hint"]))):
                title = clean(record["title_hint"]).replace("|", "\\|")
                researcher = clean(record["folder_researcher"]).replace("_", " ") or "Unassigned"
                perspective = clean(record["primary_perspective"])
                pages = clean(record["pages"]) or "?"
                doi = clean(record["doi"])
                doi_cell = f"[{doi}](https://doi.org/{doi})" if doi else "Not captured"
                if record["review_status"] == "pilot-analysis-complete":
                    status = "Pilot analysis complete"
                else:
                    status = "Needs OCR" if record["readability"] == "image-or-unreadable" else ("Limited extraction" if record["readability"] == "limited-text" else "Identified")
                stream.write(f"| {title} | {researcher} | {perspective} | {pages} | {doi_cell} | {status} |\n")
            stream.write("\n")
    unique = {record["sha256"] for record in records}
    readable = sum(record["readability"] == "text-readable" for record in records)
    limited = sum(record["readability"] == "limited-text" for record in records)
    unreadable = len(records) - readable - limited
    print(f"PDF copies: {len(records)}")
    print(f"Unique PDF contents: {len(unique)}")
    print(f"Text-readable: {readable}")
    print(f"Limited text: {limited}")
    print(f"Image or unreadable/error: {unreadable}")
    print(f"Catalog: {OUTPUT / 'jy-literature-catalog.csv'}")
    print(f"Routing map: {routing_path}")


if __name__ == "__main__":
    main()
