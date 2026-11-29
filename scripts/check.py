#!/usr/bin/env python3
"""Framework checks, run before every push and in CI. Standard library only.

Usage: python3 scripts/check.py   (exit code 0 = all checks pass)
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_LINES = 150
SECTIONS = ["## Inputs", "## Steps", "## Ready for the next step when", "## Evals"]
EVAL_FILES = ["triggers.md", "rubric.md", "results.md"]
DASHES = re.compile("[\u2013\u2014]|&mdash;|&ndash;|&#821[12];")
LOCAL_PATH = re.compile(r"(?<![\w.])(/Users/[A-Za-z]|/home/[a-z][a-z0-9_-]*/|/private/tmp/)|C:\\\\Users")
AI_CREDIT = re.compile(
    r"co-authored-by:[^\n]*(claude|gpt|copilot|gemini)|generated (with|by) (claude|chatgpt|an? ai)|written by (an? )?ai|\U0001F916",
    re.I)
DEPENDENCY_FILES = ["package.json", "requirements.txt", "pyproject.toml", "Gemfile", "go.mod", "Cargo.toml"]
TAG = re.compile(r"\[(read|result|measured|rule|seen|inferred|not verified)[\]:]")

errors = []


def fail(path, message):
    errors.append(f"{os.path.relpath(path, ROOT)}: {message}")


def tracked_files():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True).stdout
    return [os.path.join(ROOT, f) for f in out.splitlines() if os.path.isfile(os.path.join(ROOT, f))]


def check_skill(skill_md):
    folder = os.path.dirname(skill_md)
    text = open(skill_md, encoding="utf-8").read()
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return fail(skill_md, "no frontmatter")
    front = match.group(1)
    name = re.search(r"^name: *(.+)$", front, re.M)
    desc = re.search(r"^description: *(.+)$", front, re.M)
    if not name or name.group(1).strip() != os.path.basename(folder):
        fail(skill_md, "name must equal the folder name")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name.group(1).strip()) or len(name.group(1).strip()) > 64:
        fail(skill_md, "name must be lowercase kebab-case, 64 characters at most")
    if not desc or not 1 <= len(desc.group(1).strip()) <= 1024:
        fail(skill_md, "description must be 1 to 1024 characters")
    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        fail(skill_md, f"{lines} lines, more than {MAX_LINES}")
    for section in SECTIONS:
        if section not in text:
            fail(skill_md, f"missing section '{section}'")
    assets = os.path.join(folder, "assets")
    if not os.path.isdir(assets) or not any(f.endswith(".md") for f in os.listdir(assets)):
        fail(skill_md, "assets/ needs a markdown template")
    # Evals live in the plugin's evals/<skill>/ (claude plugin eval refuses an eval dir inside skills/).
    plugin = os.path.dirname(os.path.dirname(folder))
    evals = os.path.join(plugin, "evals", os.path.basename(folder))
    rel = os.path.relpath(evals, ROOT)
    for f in EVAL_FILES:
        if not os.path.isfile(os.path.join(evals, f)):
            fail(skill_md, f"{rel}/{f} is missing")
    cases = [c for c in (os.listdir(evals) if os.path.isdir(evals) else []) if os.path.isfile(os.path.join(evals, c, "prompt.md"))]
    if not cases:
        fail(skill_md, f"{rel}/ needs at least one case with a prompt.md")
    for c in cases:
        graders = os.path.join(evals, c, "graders")
        texts = [open(os.path.join(graders, g), encoding="utf-8").read() for g in os.listdir(graders)] if os.path.isdir(graders) else []
        if not any("type: tool_used" in g for g in texts):
            fail(skill_md, f"{rel}/{c} needs a tool_used grader that checks the skill fired")
        if not any("type: llm" in g for g in texts):
            fail(skill_md, f"{rel}/{c} needs at least one llm grader for quality")


def check_links(path):
    text = open(path, encoding="utf-8").read()
    for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
        if re.match(r"[a-z]+:", link):
            continue
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(path), link))):
            fail(path, f"broken link {link}")


def check_decision_log(path):
    text = open(path, encoding="utf-8").read()
    entries = re.split(r"\n## ", text)[1:]
    if not entries:
        fail(path, "no entries")
    for entry in entries:
        title = entry.splitlines()[0]
        evidence = re.search(r"\*\*Evidence:\*\*(.*?)(?=\n- \*\*|\Z)", entry, re.S)
        if not evidence or not TAG.search(evidence.group(1)):
            fail(path, f"entry '{title}' has no evidence tagged [read], [result], [measured], [rule], [seen], [inferred] or [not verified]")
        if "**Would change it:**" not in entry:
            fail(path, f"entry '{title}' does not say what would change it")


def main():
    files = tracked_files()
    for f in files:
        rel = os.path.relpath(f, ROOT)
        if rel.startswith("scripts/"):
            continue
        if not f.endswith((".md", ".txt", ".json", ".yml", ".yaml")):
            continue
        text = open(f, encoding="utf-8").read()
        for number, line in enumerate(text.splitlines(), 1):
            if DASHES.search(line):
                fail(f, f"line {number}: em or en dash")
            if LOCAL_PATH.search(line):
                fail(f, f"line {number}: local path")
            if AI_CREDIT.search(line):
                fail(f, f"line {number}: AI attribution")
        if f.endswith(".md"):
            check_links(f)
    skills = [f for f in files if os.path.basename(f) == "SKILL.md"]
    if not skills:
        errors.append("no SKILL.md found")
    for f in skills:
        check_skill(f)
    logs = [f for f in files if os.path.basename(f) == "decision-log.md" and "/examples/" in f]
    if not logs:
        errors.append("examples/ needs at least one filled decision-log.md")
    for f in logs:
        check_decision_log(f)
    for dep in DEPENDENCY_FILES:
        if os.path.exists(os.path.join(ROOT, dep)):
            errors.append(f"{dep} found: add a dependency audit to scripts/check.sh before merging")
    if errors:
        print("check failed:")
        for e in errors:
            print("  " + e)
        return 1
    print(f"check passed: {len(skills)} skills, {len(logs)} decision log(s), {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
