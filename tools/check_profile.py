#!/usr/bin/env python3
"""Check the bilingual profile offline. Use --checkouts DIR for pinned Git data.

DIR contains one local Git checkout per linked project, named after the repository.
No script from another repository is executed. Use --write-figures to regenerate
the two static figures after reviewing the paired scores.
"""
import argparse
import csv
import io
import json
import re
import statistics
import subprocess
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNER = "https://github.com/Zhi-Chao-PAN/"
PIN = re.compile(r"([\w-]+)/(tree|blob)/([a-f0-9]{40})(/[\w./-]+)?")
RELEASES = {
    "research-agent-bench/releases/tag/reviewer-snapshot-2026-09-23-r2",
    "lora-robustness-reproduction/releases/tag/reviewer-snapshot-2026-09-23",
}
COUNTS = (59, 208, 56)
LOW, MEAN, HIGH = -0.002687, 0.001581, 0.005901


def require(condition, message):
    if not condition:
        raise ValueError(message)


def figure(lang):
    """One axis for both the confidence interval and its zero marker."""
    en = lang == "en"
    total = sum(COUNTS)
    labels = ["wins", "ties", "losses"] if en else ["胜", "平", "负"]
    heading = f"{total} paired queries" if en else f"{total} 条配对查询"
    metric = "Mean difference" if en else "均值差"
    ci = "95% interval" if en else "95% 区间"
    legend = [f"{c} {label}" for c, label in zip(COUNTS, labels)]
    left, right = 26, 574
    points = [left + (right - left) * sum(COUNTS[:i]) / total for i in range(4)]
    segments = []
    for i, color in enumerate(("#006d61", "#dbe2e6", "#a53b16")):
        x, width = points[i], points[i + 1] - points[i]
        segments.append(f'<rect x="{x:.2f}" y="58" width="{width:.2f}" height="21" fill="{color}"/>')
        segments.append(f'<text x="{x + width / 2:.2f}" y="105">{legend[i]}</text>')
    bars = "\n    ".join(segments)
    scale = (right - left) / 0.012
    a, b, mid = [300 + value * scale for value in (LOW, HIGH, MEAN)]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 244" role="img" aria-labelledby="title desc" lang="{lang}">
  <title id="title">{heading} · nDCG@10</title>
  <desc id="desc">{", ".join(legend)}. {metric} {MEAN:+.6f}. {ci} [{LOW:.6f}, {HIGH:+.6f}]</desc>
  <rect width="600" height="244" rx="16" fill="#f4f7f8"/>
  <g font-family="system-ui, sans-serif" font-size="18" fill="#192f41">
    <text x="26" y="37" font-weight="700" font-size="22">{heading}</text>
    <text x="574" y="37" text-anchor="end">nDCG@10</text>
    <g text-anchor="middle" font-weight="600">
    {bars}
    </g>
    <path d="M26 125H574" stroke="#c4cfd3"/>
    <text x="26" y="156" font-weight="700">{metric}  {MEAN:+.6f}</text>
    <text x="574" y="156" text-anchor="end">{ci}</text>
    <path d="M26 188H574" stroke="#bec8cc" stroke-width="2"/>
    <path d="M300 165V206" stroke="#536372" stroke-width="2" stroke-dasharray="4 3"/>
    <path d="M{a:.2f} 188H{b:.2f} M{a:.2f} 178V198 M{b:.2f} 178V198" stroke="#173c57" stroke-width="4"/>
    <circle cx="{mid:.2f}" cy="188" r="8" fill="#006d61" stroke="#fff" stroke-width="2"/>
    <text x="{a:.2f}" y="226" text-anchor="middle">{LOW:.6f}</text>
    <text x="300" y="226" text-anchor="middle">0</text>
    <text x="574" y="226" text-anchor="end">{HIGH:+.6f}</text>
  </g>
</svg>
'''


def links(text, lang):
    other = "README.zh-CN.md" if lang == "en" else "README.md"
    expected = {other, f"figures/paired-{lang}.svg"}
    links = re.findall(r"\]\(([^)]+)\)", text)
    require(expected.issubset(links), "Missing language switch or figure")
    require(text.count("<details>") == text.count("</details>") == 3, "Broken fold")
    result = set()
    for url in links:
        if url in expected:
            continue
        if url.startswith("https://www.panzhichao.com/") or url == "https://www.panzhichao.com":
            result.add(url.replace(".com/zh", ".com"))
            continue
        require(url.startswith(OWNER), f"Unexpected link {url}")
        path = url[len(OWNER):]
        require(path in RELEASES or (PIN.fullmatch(path) and ".." not in path),
                f"Use an immutable project link for {path}")
        result.add(path)
    require(RELEASES <= result, "Missing reference releases")
    return result


def verify_data(read):
    bench = "research-agent-bench"
    rows = list(csv.DictReader(io.StringIO(read(bench, "results/paired_agent_preset6_per_query.csv"))))
    deltas = [float(row["agent_exp"]) - float(row["preset6_exp"]) for row in rows]
    wins, losses = sum(x > 1e-12 for x in deltas), sum(x < -1e-12 for x in deltas)
    require(len({r["query_id"] for r in rows}) == len(rows), "Repeated query")
    require((wins, len(rows) - wins - losses, losses) == COUNTS, "Counts changed")
    summary = json.loads(read(bench, "results/summary.json"))["paired_bootstrap_agent_minus_preset6_exp"]
    require(round(statistics.mean(deltas), 6) == round(summary["mean"], 6) == MEAN, "Mean changed")
    require(tuple(round(x, 6) for x in summary["ci95"]) == (LOW, HIGH), "Interval changed")
    method = read(bench, "METHOD_NOTE_EN.md")
    require("0.307044" in method and "0.307294" in method, "Check the separate r2 result")

    def fixture(file):
        data = read("llm-evaluation-playbook", "examples/synthetic-saas-analysis/" + file)
        records = [json.loads(line, parse_float=Decimal) for line in data.splitlines()
                   if line.strip() and not line.lstrip().startswith("#")]
        indexed = {r["id"]: r for r in records}
        require(len(indexed) == len(records) == 2, f"Check IDs in {file}")
        return indexed

    rules = fixture("tolerances_judge.json")
    before, after = fixture("baseline_judge.jsonl"), fixture("candidate_judge.jsonl")
    for key, kind, values in [
        ("T1-next-quarter-mrr", "relative", ("4817500", "0.02", "4830000", "5100000")),
        ("T2-churn-impact-pp", "points", ("5.97", "0.5", "6.48", "5.8")),
    ]:
        spec = rules[key]["spec"]
        observed = (rules[key]["expected"], spec["value"], before[key]["answer"], after[key]["answer"])
        require(kind == spec["type"] and observed == tuple(map(Decimal, values)), f"Check {key}")


def check(checkouts=None, write_figures=False, root=ROOT):
    indexed = {}
    commands = set()
    for lang, file in (("en", "README.md"), ("zh", "README.zh-CN.md")):
        text = (root / file).read_text(encoding="utf-8")
        indexed[lang] = links(text, lang)
        example = re.findall(r"```sh\n(.*?)```", text, flags=re.S)
        require(len(example) == 1, f"Check the example in {file}")
        commands.add(example[0])
        rows = [re.findall(r"[0-9][0-9,.]*", row) for row in text.partition("<details>")[0].splitlines()
                if row.startswith("|")]
        require([r for r in rows if r] == [["4,817,500", "5.97"], ["4,830,000", "6.48"],
                                          ["5,100,000", "5.80"]], f"Check the table in {file}")
        alt = re.search(r"!\[([^\]]+)\]\(figures/", text)
        require(alt is not None, f"Missing accessible chart description in {file}")
        labels = re.findall(r"[+−-]?\d+(?:\.\d+)?", alt[1])
        expected = [str(sum(COUNTS)), *map(str, COUNTS), f"{MEAN:+.6f}", "95",
                    f"{LOW:.6f}".replace("-", "−"), f"{HIGH:+.6f}"]
        require(labels == expected, f"Check chart description in {file}")
        for value in ("4,913,850", "0.307044", "0.307294"):
            require(value in text, f"Missing {value} in {file}")
    require(len(commands) == 1, "Different commands by language")
    require(indexed["en"] == indexed["zh"], "Links differ by language")
    pins = {}
    for entry in sorted(indexed["en"]):
        match = PIN.fullmatch(entry)
        if not match:
            continue
        name, kind, sha, path = match.groups()
        require(pins.setdefault(name, sha) == sha, f"Multiple snapshots for {name}")
        if checkouts:
            target = sha + (":" + path[1:] if path else "^{tree}")
            actual = subprocess.check_output(["git", "-C", checkouts / name, "cat-file", "-t", target])
            require(actual.decode().strip() == kind, f"Unexpected object for {entry}")
    require(len(pins) == 14, "Check the project inventory")
    if checkouts:
        def read(name, file):
            return subprocess.check_output(["git", "-C", checkouts / name, "show", pins[name] + ":" + file],
                                           encoding="utf-8")
        verify_data(read)
    for lang in ("en", "zh"):
        file = root / "figures" / f"paired-{lang}.svg"
        if write_figures:
            file.write_text(figure(lang), encoding="utf-8")
        require(file.read_text(encoding="utf-8") == figure(lang), f"Stale figure {file.name}")
    return pins


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkouts", type=Path, help="Directory of local Git repositories")
    parser.add_argument("--write-figures", action="store_true", help="Regenerate the two SVGs")
    args = parser.parse_args()
    result = check(args.checkouts, args.write_figures)
    print(f"Both languages agree on {len(result)} projects. Figures match.")
    if args.checkouts:
        print("Pinned Git objects, synthetic example and archived retrieval statistics verified.")
