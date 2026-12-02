#!/usr/bin/env python3
"""Download the twelve source papers into ./ai_foundations_top12_pdfs/.

Existing files are left in place. arXiv is tried first; a mirror URL, then
Semantic Scholar, is used only if that fails.
"""

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUTPUT_DIR = Path("ai_foundations_top12_pdfs")

# num, part folder, filename stem, title, arXiv id, optional mirror URLs
PAPERS = [
    ("01", "Part_I_Inference_and_Reasoning", "BitNet_b1_58_1bit_LLMs",
     "The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits", "2402.17764", []),
    ("02", "Part_I_Inference_and_Reasoning", "Scaling_LLM_Test_Time_Compute",
     "Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters", "2408.03314", []),
    ("03", "Part_I_Inference_and_Reasoning", "Block_Diffusion_LLMs",
     "Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models", "2503.09573", []),
    ("04", "Part_I_Inference_and_Reasoning", "EAGLE_3_Inference_Acceleration",
     "EAGLE-3: Scaling up Inference Acceleration of Large Language Models via Training-Time Test", "2503.01840", []),
    ("05", "Part_II_JEPA_World_Models", "V_JEPA_2_Understanding_Prediction_Planning",
     "V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning", "2506.09985", []),
    ("06", "Part_III_Memory_and_Harnesses", "Titans_Learning_to_Memorize_at_Test_Time",
     "Titans: Learning to Memorize at Test Time", "2501.00663", []),
    ("07", "Part_IV_Agentic_Security_Attacks", "Sleeper_Agents_Deceptive_LLMs",
     "Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training", "2401.05566", []),
    ("08", "Part_IV_Agentic_Security_Attacks", "AgentDojo_Dynamic_Environment",
     "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses", "2406.13352", [
         "https://proceedings.neurips.cc/paper_files/paper/2024/file/94f25b19918068652651f8c39b06f786-Paper-Datasets_and_Benchmarks_Track.pdf",
     ]),
    ("09", "Part_IV_Agentic_Security_Attacks", "AgentPoison_Memory_Poisoning",
     "AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases", "2407.12784", []),
    ("10", "Part_V_Agentic_Security_Defenses", "Instruction_Hierarchy_Privileged_Instructions",
     "The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions", "2404.13208", []),
    ("11", "Part_V_Agentic_Security_Defenses", "MELON_Provable_Defense_Indirect_Injection",
     "MELON: Provable Defense Against Indirect Prompt Injection Attacks in AI Agents", "2502.05174", [
         "https://openreview.net/pdf?id=J4r9B2nN0B",
     ]),
    ("12", "Part_V_Agentic_Security_Defenses", "CaMeL_Defending_Prompt_Injections_by_Design",
     "Defending Prompt Injections by Design (CaMeL)", "2503.18813", []),
]

HEADERS = {"User-Agent": "ai-foundations-top12/1.0", "Accept": "application/pdf,application/json,*/*"}


def download(url: str, dest: Path) -> bool:
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
        if data[:5] == b"%PDF-" and len(data) > 10_000:
            dest.write_bytes(data)
            return True
    except Exception:
        return False
    return False


def semantic_scholar_pdf(title: str) -> str | None:
    query = urllib.parse.quote(title)
    url = (
        "https://api.semanticscholar.org/graph/v1/paper/search"
        f"?query={query}&limit=1&fields=openAccessPdf,externalIds"
    )
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=20) as resp:
            hits = json.loads(resp.read().decode()).get("data") or []
    except Exception:
        return None
    if not hits:
        return None
    pdf = (hits[0].get("openAccessPdf") or {}).get("url")
    if pdf:
        return pdf
    arxiv_id = (hits[0].get("externalIds") or {}).get("ArXiv")
    return f"https://arxiv.org/pdf/{arxiv_id}.pdf" if arxiv_id else None


def fetch(dest: Path, title: str, arxiv: str, mirrors: list[str]) -> bool:
    for url in [f"https://arxiv.org/pdf/{arxiv}.pdf", *mirrors]:
        if download(url, dest):
            return True
        time.sleep(1)
    fallback = semantic_scholar_pdf(title)
    return bool(fallback and download(fallback, dest))


def main() -> None:
    failures = []
    for num, part, slug, title, arxiv, mirrors in PAPERS:
        dest = OUTPUT_DIR / part / f"{num}_{slug}.pdf"
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and dest.stat().st_size > 10_000:
            print(f"[skip] {dest.name}")
            continue

        print(f"[{num}/12] {title}")
        if fetch(dest, title, arxiv, mirrors):
            print(f"  saved {dest.stat().st_size // 1024} KB")
        else:
            print(f"  failed (arXiv:{arxiv})")
            failures.append((num, title, arxiv))
        time.sleep(1)

    print(f"\n{len(PAPERS) - len(failures)}/{len(PAPERS)} papers in ./{OUTPUT_DIR}/")
    for num, title, arxiv in failures:
        print(f"  [{num}] {title}  https://arxiv.org/pdf/{arxiv}.pdf")


if __name__ == "__main__":
    main()
