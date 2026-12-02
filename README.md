# AI Foundations: Top 12

![Spiral-bound print of the Top 12 compendium](cover.jpg)

Download the CC BY 4.0 papers: [AI_Foundations_Top12_Individual_Papers.zip](https://github.com/nudro/ai-foundation-papers/releases/latest/download/AI_Foundations_Top12_Individual_Papers.zip)

Scripts that download twelve papers from 2024-2026 and build duplex-ready US Letter PDFs on your machine. This repository does not redistribute the papers. You fetch each PDF from its canonical source when you build.

Requires Python 3.10 or newer.

## Quickstart

```bash
pip install "pypdf>=5" "reportlab>=4"
python3 built_top12_book.py
python3 print_ready.py --mode single
python3 print_ready.py --mode volumes
```

`built_top12_book.py` downloads each paper from `https://arxiv.org/pdf/<id>`. AgentDojo and MELON also have a NeurIPS or OpenReview URL, used only if the arXiv download fails. Print files are written to `print_ready_volumes/`. Each part and each paper starts on a right-hand page.

| Mode | Output |
| --- | --- |
| `single` | `AI_Foundations_Top12_Compendium.pdf` (all 12) |
| `volumes` | `Volume_I_Inference_and_World_Models.pdf` (01-05) |
| | `Volume_II_Harnesses_and_Threat_Models.pdf` (06-09) |
| | `Volume_III_Agentic_Security_Defenses.pdf` (10-12) |

The compendium and both multi-paper volumes mix licenses. Build them locally. Do not upload them to a public release unless every included paper allows redistribution.

## Copyright

Licenses below were read from each paper's arXiv abstract page on 2 December 2026 (`https://arxiv.org/abs/<id>` and the arXiv API). The first page of the local PDF was checked for an embedded copyright line. `CC-Licensed — Redistributable` means the arXiv license URI is Creative Commons BY, BY-SA, BY-NC, or CC0. The arXiv non-exclusive license lets arXiv host the paper. It does not let this repository republish the PDF.

Release `v1.0-top12` contains only `AI_Foundations_Top12_Individual_Papers.zip`: papers 02, 03, 05, 06, 11, and 12, each CC BY 4.0. Papers 01, 04, 07, 08, 09, and 10 are not in that release. The full compendium is not in that release, because it includes the non-exclusive papers. Paper 11's PDF also says `Learning, Vancouver, Canada. PMLR 267, 2025. Copyright 2025.` Paper 12's PDF also says `(c) 2025 Google DeepMind. All rights reserved.`

| # | Title and authors | Canonical source | Detected license / copyright notice | Redistribution status |
| --- | --- | --- | --- | --- |
| 01 | The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits. Shuming Ma et al. | [arXiv:2402.17764](https://arxiv.org/abs/2402.17764) | arXiv.org perpetual, non-exclusive license to distribute. Local PDF: `arXiv:2402.17764v1`. | arXiv Non-Exclusive License — Fetch Directly from Source |
| 02 | Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters. Charlie Snell et al. | [arXiv:2408.03314](https://arxiv.org/abs/2408.03314) | CC BY 4.0 (`http://creativecommons.org/licenses/by/4.0/`). Local PDF: `arXiv:2408.03314v1`. | CC-Licensed — Redistributable |
| 03 | Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models. Marianne Arriola et al. | [arXiv:2503.09573](https://arxiv.org/abs/2503.09573) | CC BY 4.0. Local PDF: `arXiv:2503.09573v3`. | CC-Licensed — Redistributable |
| 04 | EAGLE-3: Scaling up Inference Acceleration of Large Language Models via Training-Time Test. Yuhui Li et al. | [arXiv:2503.01840](https://arxiv.org/abs/2503.01840) | arXiv.org perpetual, non-exclusive license to distribute. Local PDF: `arXiv:2503.01840v3`. | arXiv Non-Exclusive License — Fetch Directly from Source |
| 05 | V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning. Mido Assran et al. | [arXiv:2506.09985](https://arxiv.org/abs/2506.09985) | CC BY 4.0. Local PDF: `arXiv:2506.09985v1`. | CC-Licensed — Redistributable |
| 06 | Titans: Learning to Memorize at Test Time. Ali Behrouz et al. | [arXiv:2501.00663](https://arxiv.org/abs/2501.00663) | CC BY 4.0. Local PDF: `arXiv:2501.00663v1`. | CC-Licensed — Redistributable |
| 07 | Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training. Evan Hubinger et al. | [arXiv:2401.05566](https://arxiv.org/abs/2401.05566) | arXiv.org perpetual, non-exclusive license to distribute. Local PDF: `arXiv:2401.05566v3`. | arXiv Non-Exclusive License — Fetch Directly from Source |
| 08 | AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. Edoardo Debenedetti et al. | [arXiv:2406.13352](https://arxiv.org/abs/2406.13352) | arXiv.org perpetual, non-exclusive license to distribute. Local PDF: `arXiv:2406.13352v3`. The NeurIPS proceedings URL stored as a fallback returned HTTP 404, and no CC license was found there. | arXiv Non-Exclusive License — Fetch Directly from Source |
| 09 | AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases. Zhaorun Chen et al. | [arXiv:2407.12784](https://arxiv.org/abs/2407.12784) | arXiv.org perpetual, non-exclusive license to distribute. Local PDF: `arXiv:2407.12784v1`. | arXiv Non-Exclusive License — Fetch Directly from Source |
| 10 | The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions. Eric Wallace et al. | [arXiv:2404.13208](https://arxiv.org/abs/2404.13208) | arXiv.org perpetual, non-exclusive license to distribute. Local PDF: `arXiv:2404.13208v1`. | arXiv Non-Exclusive License — Fetch Directly from Source |
| 11 | MELON: Provable Defense Against Indirect Prompt Injection Attacks in AI Agents. Kaijie Zhu et al. | [arXiv:2502.05174](https://arxiv.org/abs/2502.05174). OpenReview fallback: [forum](https://openreview.net/forum?id=J4r9B2nN0B) (no license field in the notes API). | CC BY 4.0 on the arXiv abstract. Local PDF also says `Learning, Vancouver, Canada. PMLR 267, 2025. Copyright 2025.` | CC-Licensed — Redistributable |
| 12 | Defeating Prompt Injections by Design. Edoardo Debenedetti et al. | [arXiv:2503.18813](https://arxiv.org/abs/2503.18813) | CC BY 4.0 on the arXiv abstract. Local PDF also says `(c) 2025 Google DeepMind. All rights reserved.` | CC-Licensed — Redistributable |

Volume I is Parts I-II, Volume II is Parts III-IV, and Volume III is Part V.
