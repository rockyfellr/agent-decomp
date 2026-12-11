# Causal Decomposition of LLM Agent Failure via Oracle-State Intervention

[![EMNLP 2026](https://img.shields.io/badge/EMNLP_2026-REALM_Workshop-ED1C24)](https://aclanthology.org/2026.realm-1.6/)
[![NeurIPS 2026](https://img.shields.io/badge/NeurIPS_2026-Workshop_Poster-5B2C8D)](https://neurips.cc/virtual/2026/loc/sydney/172976)

LLM agents degrade as trajectories lengthen, and most context management methods assume that context degradation is the primary bottleneck. This repository contains an oracle-state intervention framework that tests this assumption: at the point of failure, the agent's accumulated history is replaced with ground-truth structured state, and recovery is measured.

Across 420 failed WebArena trajectories from Qwen3.5-27B and GPT-5.2, replacing context after failure recovers under 10% of failed trajectories, while continuously maintained oracle state improves success by 19–38%. Post hoc context repair rarely rescues failed agents, and progress on agentic systems will require improving planning and execution alongside context engineering.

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
