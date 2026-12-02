# AI Foundations: Top 12

Twelve papers from 2024–2026 on fast inference, JEPA world models, and agentic security, set as duplex-ready US Letter PDFs for a print shop.

Requires Python 3.10 or newer. Papers are downloaded from arXiv when you build and are not stored in this repo.

## Run

```bash
pip install "pypdf>=5" "reportlab>=4"
python built_top12_book.py                  # download the twelve papers
python print_ready.py --mode single         # one PDF (the default)
python print_ready.py --mode volumes        # three PDFs
```

Files land in `print_ready_volumes/`. Each part and each paper starts on a right-hand page.

| Mode | Output |
| --- | --- |
| `single` | `AI_Foundations_Top12_Compendium.pdf` (all 12) |
| `volumes` | `Volume_I_Inference_and_World_Models.pdf` (01–05) |
| | `Volume_II_Harnesses_and_Threat_Models.pdf` (06–09) |
| | `Volume_III_Agentic_Security_Defenses.pdf` (10–12) |

## Table of contents

### Part I — Fast Inference, Diffusion LMs, and Test-Time Compute

1. **The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits** — Ma et al., 2024. [arXiv:2402.17764](https://arxiv.org/abs/2402.17764)
2. **Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters** — Snell et al., 2024. [arXiv:2408.03314](https://arxiv.org/abs/2408.03314)
3. **Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models** — Arriola et al., 2025. [arXiv:2503.09573](https://arxiv.org/abs/2503.09573)
4. **EAGLE-3: Scaling up Inference Acceleration of Large Language Models via Training-Time Test** — Li et al., 2025. [arXiv:2503.01840](https://arxiv.org/abs/2503.01840)

### Part II — JEPA Latent World Models

5. **V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning** — Assran et al., 2025. [arXiv:2506.09985](https://arxiv.org/abs/2506.09985)

### Part III — Long-Horizon Memory

6. **Titans: Learning to Memorize at Test Time** — Behrouz et al., 2024. [arXiv:2501.00663](https://arxiv.org/abs/2501.00663)

### Part IV — Agentic Security: Attacks and Benchmarks

7. **Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training** — Hubinger et al., 2024. [arXiv:2401.05566](https://arxiv.org/abs/2401.05566)
8. **AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses** — Debenedetti et al., 2024. [arXiv:2406.13352](https://arxiv.org/abs/2406.13352)
9. **AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases** — Chen et al., 2024. [arXiv:2407.12784](https://arxiv.org/abs/2407.12784)

### Part V — Agentic Security: Defenses

10. **The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions** — Wallace et al., 2024. [arXiv:2404.13208](https://arxiv.org/abs/2404.13208)
11. **MELON: Provable Defense Against Indirect Prompt Injection Attacks in AI Agents** — Zhu et al., 2025. [arXiv:2502.05174](https://arxiv.org/abs/2502.05174)
12. **Defending Prompt Injections by Design (CaMeL)** — Debenedetti et al., 2025. [arXiv:2503.18813](https://arxiv.org/abs/2503.18813)

Volume I is Parts I–II, Volume II is Parts III–IV, and Volume III is Part V.
