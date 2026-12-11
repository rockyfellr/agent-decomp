# Causal Decomposition of LLM Agent Failure via Oracle-State Intervention

[![EMNLP 2026](https://img.shields.io/badge/EMNLP_2026-REALM_Workshop-ED1C24)](https://aclanthology.org/2026.realm-1.6/)
[![NeurIPS 2026](https://img.shields.io/badge/NeurIPS_2026-Workshop_Poster-5B2C8D)](https://neurips.cc/virtual/2026/loc/sydney/172976)

Leqi Jia, Muhammad Saadat, Marlin Wong, Adithya Venkatesh, Kiran Nijjer

## Abstract

LLM agents degrade as trajectories lengthen, motivating current research on context management methods that compress, filter, or restructure history. All of these methods share the untested assumption that context degradation is the primary bottleneck of agentic systems. To test this hypothesis, we introduce an oracle-state intervention framework that decomposes agent failure modes, isolates context as a causal variable by replacing a failing agent's accumulated history with ground-truth structured state, and measures recovery. Across 420 failed WebArena trajectories with two models (Qwen3.5-27B and GPT-5.2), we find that context management is effective but not in the way commonly assumed in recent literature. In the default WebArena Qwen and GPT configurations, replacing context after failure recovers under 10% of failed trajectories. Additionally, independent human annotators attribute only 11.7% of failures to context-caused errors. The remaining 58–74% of failures persist even after both context and environment are restored, and the convergence between intervention-based and human-attribution estimates suggests that context availability explains only a minority of failures. Yet continuous oracle state throughout the trajectory improves success by 19-38%, and the gap between oracle-maintained and self-generated state widens from 7% to 18% as trajectories lengthen. This causal intervention framework reveals that post hoc context repair rarely rescues failed agents, while continuously maintained privileged state improves long horizon execution. Moreover, our findings suggest that progress on agentic systems will require improving planning and execution capabilities alongside context engineering, rather than treating context quality as the dominant bottleneck.

## Repository Structure

```
agent/       ReAct and StateAct agents
oracle/      Oracle state generation (Claude Sonnet 4.6)
harness/     Evaluation harness for all experimental conditions
baselines/   Sliding window, observation masking, ACON, AgentDiet, perfect retrieval
annotator/   Annotation interface for critical-step and failure attribution labels
scripts/     Environment setup, batch runners, and analysis
webarena/    Vendored WebArena browser environment and evaluators
```

## Setup

```sh
conda create -n agent-decomp python=3.11 -y
conda activate agent-decomp
pip install -r requirements.txt
playwright install chromium
```

Experiments use the Shopping, Shopping Admin, Reddit, and GitLab environments from WebArena; `scripts/setup_webarena.sh` deploys them with Docker. Site URLs and `OPENROUTER_API_KEY` are read from a `.env` file at the repository root.

## Citation

```bibtex
@inproceedings{jia-etal-2026-causal,
    title = "Causal Decomposition of {LLM} Agent Failure via Oracle-State Intervention",
    author = "Jia, Leqi and Saadat, Muhammad and Wong, Marlin and Venkatesh, Adithya and Nijjer, Kiran",
    editor = "Kamalloo, Ehsan and Gontier, Nicolas and Rozanov, Nikolai and Hashemzadeh, Maryam and Arora, Akhil",
    booktitle = "Proceedings of the Second Workshop for {RE}search on Agent Language Models ({REALM} 2026)",
    month = oct,
    year = "2026",
    address = "Budapest, Hungary",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2026.realm-1.6/",
    doi = "10.18653/2026.realm-1.6",
    pages = "68--85",
}
```

## License

This project is released under the MIT License.
