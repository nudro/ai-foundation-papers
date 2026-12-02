#!/usr/bin/env python3
"""Build duplex-ready US Letter PDFs for a print shop.

    python print_ready.py --mode single    # one compendium (default)
    python print_ready.py --mode volumes   # three volumes

Reads ./ai_foundations_top12_pdfs/ (see built_top12_book.py) and writes
./print_ready_volumes/. Parts and papers start on a right-hand page.
"""

import argparse
import io
from pathlib import Path

from pypdf import PageObject, PdfReader, PdfWriter, Transformation
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

INPUT_DIR = Path("ai_foundations_top12_pdfs")
OUTPUT_DIR = Path("print_ready_volumes")

INK = HexColor("#1E1E24")
MUTED = HexColor("#5A5A66")
ORANGE = HexColor("#D95D39")
CREAM = HexColor("#F7F3EE")
RULE = HexColor("#D6D2CC")

# folder, part title, blurb, papers as (num, stem, title, citation)
PARTS = [
    (
        "Part_I_Inference_and_Reasoning",
        "Part I: Fast Inference, Diffusion LMs & Test-Time Compute",
        "Ternary weights, optimal test-time compute scaling, block diffusion, and multi-layer speculative decoding.",
        [
            ("01", "BitNet_b1_58_1bit_LLMs", "The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits", "Ma et al. (2024) | arXiv:2402.17764"),
            ("02", "Scaling_LLM_Test_Time_Compute", "Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters", "Snell et al. (2024) | arXiv:2408.03314"),
            ("03", "Block_Diffusion_LLMs", "Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models", "Arriola et al. (2025) | arXiv:2503.09573"),
            ("04", "EAGLE_3_Inference_Acceleration", "EAGLE-3: Scaling up Inference Acceleration of Large Language Models via Training-Time Test", "Li et al. (2025) | arXiv:2503.01840"),
        ],
    ),
    (
        "Part_II_JEPA_World_Models",
        "Part II: JEPA Latent World Models",
        "Scaled self-supervised latent video prediction and zero-shot action-conditioned planning.",
        [
            ("05", "V_JEPA_2_Understanding_Prediction_Planning", "V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning", "Assran et al. (2025) | arXiv:2506.09985"),
        ],
    ),
    (
        "Part_III_Memory_and_Harnesses",
        "Part III: Long-Horizon Memory Architectures",
        "Surprise-driven neural test-time memory scaling past 2M tokens.",
        [
            ("06", "Titans_Learning_to_Memorize_at_Test_Time", "Titans: Learning to Memorize at Test Time", "Behrouz et al. (2024) | arXiv:2501.00663"),
        ],
    ),
    (
        "Part_IV_Agentic_Security_Attacks",
        "Part IV: Agentic Security: Threat Models, Attacks & Benchmarks",
        "Weight-level sleeper backdoors, stateful indirect prompt injection, and persistent RAG/memory poisoning.",
        [
            ("07", "Sleeper_Agents_Deceptive_LLMs", "Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training", "Hubinger et al. (2024) | arXiv:2401.05566"),
            ("08", "AgentDojo_Dynamic_Environment", "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses", "Debenedetti et al. (2024) | arXiv:2406.13352"),
            ("09", "AgentPoison_Memory_Poisoning", "AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases", "Chen et al. (2024) | arXiv:2407.12784"),
        ],
    ),
    (
        "Part_V_Agentic_Security_Defenses",
        "Part V: Agentic Security: Privilege, Runtime Detection & Isolation",
        "OS-style instruction privilege rings, masked re-execution state-collapse detection, and capability-based isolation.",
        [
            ("10", "Instruction_Hierarchy_Privileged_Instructions", "The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions", "Wallace et al. (2024) | arXiv:2404.13208"),
            ("11", "MELON_Provable_Defense_Indirect_Injection", "MELON: Provable Defense Against Indirect Prompt Injection Attacks in AI Agents", "Zhu et al. (2025) | arXiv:2502.05174"),
            ("12", "CaMeL_Defending_Prompt_Injections_by_Design", "Defending Prompt Injections by Design (CaMeL)", "Debenedetti et al. (2025) | arXiv:2503.18813"),
        ],
    ),
]


def edition(filename, label, title, subtitle, parts):
    return {"filename": filename, "label": label, "title": title, "subtitle": subtitle, "parts": parts}


COMPENDIUM = edition(
    "AI_Foundations_Top12_Compendium.pdf",
    "CURATED ANTHOLOGY",
    "AI Foundations: Fast Inference, JEPA World Models & Agentic Security",
    "12 papers on speculative and diffusion acceleration, latent world models, test-time memory, and agentic security (2024-2026).",
    PARTS,
)

VOLUMES = [
    edition(
        "Volume_I_Inference_and_World_Models.pdf",
        "VOLUME I",
        "Inference and World Models",
        "Ternary weights, test-time compute, block diffusion, speculative decoding, and latent video prediction.",
        PARTS[0:2],
    ),
    edition(
        "Volume_II_Harnesses_and_Threat_Models.pdf",
        "VOLUME II",
        "Memory, Harnesses, and Threat Models",
        "Test-time memory, sleeper agents, prompt-injection benchmarks, and memory poisoning.",
        PARTS[2:4],
    ),
    edition(
        "Volume_III_Agentic_Security_Defenses.pdf",
        "VOLUME III",
        "Agentic Security Defenses",
        "Instruction privilege, masked re-execution, and capability-based isolation.",
        PARTS[4:5],
    ),
]


def wrap(c, text, font, size, width):
    lines, current = [], []
    for word in text.split():
        trial = " ".join(current + [word])
        if c.stringWidth(trial, font, size) <= width:
            current.append(word)
        else:
            if current:
                lines.append(" ".join(current))
            current = [word]
    if current:
        lines.append(" ".join(current))
    return lines


def render(draw):
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=letter)
    draw(c)
    c.save()
    buf.seek(0)
    return list(PdfReader(buf).pages)


def blank():
    return render(lambda c: c.showPage())[0]


def cover(label, title, subtitle):
    def draw(c):
        w, h = letter
        c.setFillColor(CREAM)
        c.rect(0, h - 320, w, 320, fill=1, stroke=0)
        c.setFillColor(ORANGE)
        c.rect(64, h - 90, 72, 5, fill=1, stroke=0)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(64, h - 115, f"{label}  |  TOP 12 PAPERS (2024-2026)")
        c.setFillColor(INK)
        y = h - 165
        for line in wrap(c, title, "Helvetica-Bold", 25, w - 128):
            c.setFont("Helvetica-Bold", 25)
            c.drawString(64, y, line)
            y -= 33
        y -= 14
        c.setFillColor(MUTED)
        for line in wrap(c, subtitle, "Helvetica", 12.5, w - 128):
            c.setFont("Helvetica", 12.5)
            c.drawString(64, y, line)
            y -= 19
        c.setStrokeColor(RULE)
        c.line(64, 130, w - 64, 130)
        c.setFillColor(MUTED)
        c.setFont("Helvetica-Bold", 9.5)
        c.drawString(64, 108, "PRINT NOTES")
        c.setFont("Helvetica", 9.5)
        c.drawString(64, 92, 'US Letter, duplex. Each part and each paper starts on a right-hand page.')
        c.showPage()

    return render(draw)[0]


def divider(title, blurb, count):
    def draw(c):
        w, h = letter
        c.setFillColor(CREAM)
        c.rect(54, h / 2 - 120, w - 108, 250, fill=1, stroke=0)
        c.setFillColor(ORANGE)
        c.rect(84, h / 2 + 88, 54, 4, fill=1, stroke=0)
        c.setFont("Helvetica-Bold", 10.5)
        papers = "1 PAPER" if count == 1 else f"{count} PAPERS"
        c.drawString(84, h / 2 + 68, f"SECTION  |  {papers}")
        c.setFillColor(INK)
        y = h / 2 + 32
        for line in wrap(c, title, "Helvetica-Bold", 20, w - 168):
            c.setFont("Helvetica-Bold", 20)
            c.drawString(84, y, line)
            y -= 27
        y -= 10
        c.setFillColor(MUTED)
        for line in wrap(c, blurb, "Helvetica", 11.5, w - 168):
            c.setFont("Helvetica", 11.5)
            c.drawString(84, y, line)
            y -= 17
        c.showPage()

    return render(draw)[0]


def toc_pages(label, title, entries):
    buf = io.BytesIO()
    w, h = letter
    c = canvas.Canvas(buf, pagesize=letter)

    def header(continued=False):
        c.setFillColor(ORANGE)
        c.setFont("Helvetica-Bold", 10)
        suffix = " (CONTINUED)" if continued else ""
        c.drawString(64, h - 64, f"{label}  |  TABLE OF CONTENTS{suffix}")
        c.setFillColor(INK)
        y = h - 88
        heading = "Contents (Continued)" if continued else title
        for line in wrap(c, heading, "Helvetica-Bold", 16.5, w - 128):
            c.setFont("Helvetica-Bold", 16.5)
            c.drawString(64, y, line)
            y -= 21
        c.setStrokeColor(RULE)
        c.line(64, y + 8, w - 64, y + 8)
        return y - 18

    y = header()
    for entry in entries:
        if entry["type"] == "part":
            if y < 120:
                c.showPage()
                y = header(True)
            y -= 8
            c.setFillColor(ORANGE)
            c.setFont("Helvetica-Bold", 11)
            c.drawString(64, y, entry["title"])
            c.setFillColor(MUTED)
            c.setFont("Helvetica-Bold", 10)
            c.drawRightString(w - 64, y, f"p. {entry['page']}")
            y -= 18
            continue

        lines = wrap(c, f"{entry['num']}. {entry['title']}", "Helvetica-Bold", 10.2, w - 185)
        if y - (len(lines) * 14 + 18) < 72:
            c.showPage()
            y = header(True)
        c.setFillColor(INK)
        for i, line in enumerate(lines):
            c.setFont("Helvetica-Bold", 10.2)
            c.drawString(76, y, line)
            if i == 0:
                c.drawRightString(w - 64, y, str(entry["page"]))
            y -= 13.5
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 9)
        c.drawString(92, y, entry["meta"])
        y -= 16

    c.showPage()
    c.save()
    buf.seek(0)
    return list(PdfReader(buf).pages)


def fit_letter(page: PageObject) -> PageObject:
    width, height = letter
    src_w, src_h = float(page.mediabox.width), float(page.mediabox.height)
    if abs(src_w - width) < 2 and abs(src_h - height) < 2:
        return page
    margin = 18.0
    scale = min((width - 2 * margin) / src_w, (height - 2 * margin) / src_h)
    placed = PageObject.create_blank_page(width=width, height=height)
    placed.merge_transformed_page(
        page,
        Transformation().scale(scale, scale).translate(
            (width - src_w * scale) / 2, (height - src_h * scale) / 2
        ),
    )
    return placed


def stamp(page, number, total, label):
    def draw(c):
        w, _h = letter
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 8.5)
        if number % 2:
            c.drawRightString(w - 42, 24, f"{label}  |  {number} of {total}")
        else:
            c.drawString(42, 24, f"{number} of {total}  |  {label}")
        c.showPage()

    page.merge_page(render(draw)[0])


def load(parts):
    loaded = []
    for folder, title, blurb, papers in parts:
        rows = []
        for num, slug, paper_title, meta in papers:
            path = INPUT_DIR / folder / f"{num}_{slug}.pdf"
            if not path.exists():
                raise FileNotFoundError(f"Missing {path}. Run built_top12_book.py first.")
            rows.append({
                "num": num,
                "title": paper_title,
                "meta": meta,
                "pages": list(PdfReader(str(path)).pages),
            })
        loaded.append((title, blurb, rows))
    return loaded


def contents(loaded, toc_count):
    """Absolute page numbers, accounting for the cover, blanks, and the TOC."""
    cursor = 3 + toc_count
    if cursor % 2 == 0:
        cursor += 1
    entries = []
    for title, _blurb, papers in loaded:
        entries.append({"type": "part", "title": title, "page": cursor})
        cursor += 2  # divider on the recto, blank verso
        for paper in papers:
            entries.append({
                "type": "paper",
                "num": paper["num"],
                "title": paper["title"],
                "meta": paper["meta"],
                "page": cursor,
            })
            cursor += len(paper["pages"])
            if cursor % 2 == 0:
                cursor += 1  # pad so the next paper starts on a recto
    return entries


def assemble(spec, loaded, front):
    pages = [(cover(spec["label"], spec["title"], spec["subtitle"]), False, "Cover"), (blank(), False, None)]
    for i, page in enumerate(front):
        pages.append((page, False, "Table of Contents" if i == 0 else None))
    if len(pages) % 2:
        pages.append((blank(), False, None))

    for title, blurb, papers in loaded:
        pages.append((divider(title, blurb, len(papers)), False, title))
        pages.append((blank(), False, None))
        for paper in papers:
            for i, raw in enumerate(paper["pages"]):
                bookmark = f"{paper['num']}. {paper['title']}" if i == 0 else None
                pages.append((fit_letter(raw), True, bookmark))
            if len(pages) % 2:
                pages.append((blank(), False, None))
    return pages


def build(spec):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    loaded = load(spec["parts"])

    toc_count = 1
    entries = contents(loaded, toc_count)
    front = toc_pages(spec["label"], spec["title"], entries)
    if len(front) != toc_count:
        entries = contents(loaded, len(front))
        front = toc_pages(spec["label"], spec["title"], entries)

    pages = assemble(spec, loaded, front)
    writer = PdfWriter()
    total = len(pages)
    for number, (page, number_it, bookmark) in enumerate(pages, start=1):
        writer.add_page(page)
        if number_it:
            stamp(writer.pages[-1], number, total, spec["label"])
        if bookmark:
            writer.add_outline_item(title=bookmark, page_number=number - 1)

    dest = OUTPUT_DIR / spec["filename"]
    with dest.open("wb") as handle:
        writer.write(handle)
    print(f"Wrote {dest} ({total} pages, {total // 2} sheets)")


def main():
    parser = argparse.ArgumentParser(description="Build duplex-ready PDFs of the Top 12 anthology.")
    parser.add_argument(
        "--mode",
        choices=("single", "volumes"),
        default="single",
        help="single: one compendium PDF (default). volumes: three separate PDFs.",
    )
    args = parser.parse_args()
    specs = VOLUMES if args.mode == "volumes" else [COMPENDIUM]
    print(f"Building {args.mode} ({len(specs)} PDF{'s' if len(specs) > 1 else ''})...")
    for spec in specs:
        build(spec)


if __name__ == "__main__":
    main()
