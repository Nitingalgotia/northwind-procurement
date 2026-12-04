"""
Check your lab work.

    python check_lab.py 5.1     # Lab 5.1: Copilot agents in your editor
    python check_lab.py 5.3     # Lab 5.3: MCP, Spaces and models

Each line is a check: ✅ done, ❌ not yet (with a hint). Run it as often as you like.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORIGINAL_TEST_COUNT = 8

results = []


def check(ok, what, hint):
    results.append(bool(ok))
    print(f"  {'✅' if ok else '❌'}  {what}" + ("" if ok else f"\n       → {hint}"))


def frontmatter(path):
    """Return (fields, body) for a Markdown file with a --- YAML header ---."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "-")):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip().strip("'\"")
    return fields, m.group(2)


def run_pytest():
    out = subprocess.run([sys.executable, "-m", "pytest", "-q", "tests"], cwd=ROOT, capture_output=True, text=True)
    count = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q", "tests"], cwd=ROOT,
                           capture_output=True, text=True)
    n = sum(1 for line in count.stdout.splitlines() if "::" in line)
    return out.returncode == 0, n, out.stdout.strip().splitlines()[-1] if out.stdout.strip() else out.stderr


def lab_5_1():
    print("\nLab 5.1 · Copilot agents in your editor\n")
    print("Part A · Agent mode")
    passed, n_tests, summary = run_pytest()
    check(passed, f"all tests pass ({summary})", "ask agent mode to fix the failing test, then run: python -m pytest -q")
    t = ROOT / "tests" / "test_approvals.py"
    src = t.read_text(encoding="utf-8") if t.exists() else ""
    same = ("def test_exactly_10_lakh_goes_to_category_manager" in src
            and 'assert route_approval(10 * LAKH) == "category_manager"' in src)
    check(same, "the fix changed the code, not the test", "the test was right: put back test_exactly_10_lakh_goes_to_category_manager as it was and fix the code instead")

    print("\nPart B · Instruction file")
    ins = ROOT / ".github" / "copilot-instructions.md"
    text = ins.read_text(encoding="utf-8") if ins.exists() else ""
    lines = [l for l in text.splitlines() if l.strip()]
    check(ins.exists(), ".github/copilot-instructions.md exists", "create it (the guide has a starter)")
    check(len(lines) >= 6 and "___" not in text, "it has real content (6+ lines, no blanks left)", "fill every ___ in the starter")
    check("test" in text.lower(), "it tells Copilot about tests", "add a rule like: every new function gets a pytest test")
    check(n_tests > ORIGINAL_TEST_COUNT, f"new tests were added ({n_tests} tests, started with {ORIGINAL_TEST_COUNT})",
          "re-run the Part B request; with your rules, Copilot should add a test")

    print("\nPart C · Skill")
    skills = sorted((ROOT / ".github" / "skills").glob("*/SKILL.md"))
    check(skills, "a skill exists in .github/skills/<name>/SKILL.md", "create .github/skills/add-unit-test/SKILL.md")
    if skills:
        fm, body = frontmatter(skills[0])
        check(fm.get("name") == skills[0].parent.name, f"its name matches its folder ({fm.get('name')!r})",
              "the name: field must equal the folder name, lowercase with hyphens")
        check(len(fm.get("description", "")) >= 20, "it has a description that says when to use it", "write one full sentence")
        check(len(body.strip().splitlines()) >= 3 and "___" not in body, "it has step-by-step instructions", "write at least 3 steps")

    print("\nPart D · Custom agent")
    agents = sorted((ROOT / ".github" / "agents").glob("*.agent.md"))
    check(agents, "a custom agent exists in .github/agents/*.agent.md", "create .github/agents/reviewer.agent.md")
    if agents:
        fm, body = frontmatter(agents[0])
        tools = fm.get("tools", "")
        check(fm.get("description"), "it has a description", "add description: to the header")
        check(tools and "edit" not in tools and "execute" not in tools, f"it is read-only (tools: {tools})",
              "list only read and search tools: tools: ['read', 'search']")
        check(len(body.strip()) > 80 and "___" not in body, "it has instructions for the reviewer", "describe what to check and how to report it")


def lab_5_3():
    print("\nLab 5.3 · MCP, Spaces and models\n")
    print("Part A · GitHub MCP server")
    mcp = ROOT / ".vscode" / "mcp.json"
    try:
        cfg = json.loads(mcp.read_text(encoding="utf-8")) if mcp.exists() else {}
    except json.JSONDecodeError as e:
        cfg = {}
        print(f"       (mcp.json is not valid JSON: {e})")
    servers = cfg.get("servers", {})
    check(any("api.githubcopilot.com/mcp" in str(s.get("url", "")) for s in servers.values()),
          ".vscode/mcp.json connects the GitHub MCP server", "add the server from the guide, Part A")

    res = ROOT / "LAB5_3_RESULTS.md"
    text = res.read_text(encoding="utf-8") if res.exists() else ""
    check(res.exists(), "LAB5_3_RESULTS.md exists", "copy the results template from the lab folder into the repo")
    check(re.search(r"#\d+", text.split("## Part B")[0]) is not None, "Part A: you recorded an issue number Copilot found through MCP",
          "write the issue numbers Copilot listed, e.g. #1")
    print("\nPart B · Copilot Space")
    check("github.com/copilot/spaces/" in text, "Part B: you recorded your Space's link", "paste the link from your browser's address bar")
    print("\nPart C · Two models")
    check(text.count("___") == 0 and text.strip() != "", "every blank in the results file is filled", "fill the remaining ___")


if __name__ == "__main__":
    lab = sys.argv[1] if len(sys.argv) > 1 else ""
    if lab == "5.1":
        lab_5_1()
    elif lab == "5.3":
        lab_5_3()
    else:
        print(__doc__)
        sys.exit(1)
    print(f"\nSCORE  {sum(results)}/{len(results)}")
