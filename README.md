# Causal Decomposition of LLM Agent Failure via Oracle-State Intervention

[![ACL Anthology](https://img.shields.io/badge/ACL_Anthology-REALM_2026-ED1C24)](https://aclanthology.org/2026.realm-1.6/)
[![NeurIPS 2026](https://img.shields.io/badge/NeurIPS_2026-Workshop_Poster-5B2C8D)](https://neurips.cc/virtual/2026/loc/sydney/172976)

This is the code for our REALM 2026 paper, which we also presented as a poster at the NeurIPS 2026 workshop *Who Verifies the Agents?*

The usual story about long-horizon agents is that they fail because of context. The history gets long, the useful parts get buried, and so most fixes are about compressing, filtering or retrieving it better. We wanted to check this directly. We take a WebArena agent at the step where it goes wrong, throw away its history, hand it the true state of the task (written by a separate oracle model that can see the live page), and let it keep going. If context were the problem, it should recover.

It mostly doesn't. Over 420 failed trajectories from Qwen3.5-27B and GPT-5.2, fixing the context after the failure recovers fewer than 10% of them, and most failures stick around even when the environment is restored too. Keeping an oracle state up to date from the very first step does help, by 19 to 38%, and the help grows as tasks get longer. So context matters, but patching it after the fact rarely saves the run. The rest is planning and execution.

![Success rate vs trajectory length](paper/figures/raw_acc_by_length.png)

Plain Qwen3.5-27B on our task suite. Past 10 steps it rarely finishes.

## Repository Layout

```
agent/       ReAct and StateAct agents
oracle/      oracle state generation (Claude Sonnet 4.6)
harness/     runs every condition: raw, self-generated state, oracle, env-only, baselines
baselines/   sliding window, observation masking, ACON, AgentDiet, perfect retrieval
annotator/   the Gradio app we used to label the critical step and failure cause
scripts/     environment setup, batch runners and analysis
webarena/    vendored WebArena browser environment and evaluators
```

## Setup

```sh
conda create -n agent-decomp python=3.11 -y
conda activate agent-decomp
pip install -r requirements.txt
playwright install chromium
```

We self-host four of the WebArena sites (Shopping, Shopping Admin, Reddit, GitLab) with `scripts/setup_webarena.sh`, but any WebArena deployment works. Put the site URLs and your `OPENROUTER_API_KEY` in a `.env` at the repo root. Trajectories come from `python -m agent.run_batch`, Experiment 3 and the baselines from `scripts/run_condition_batch.py --condition <name>`, and `scripts/run_remaining.sh` runs the whole pipeline.

## Citation

```bibtex
@inproceedings{jia-etal-2026-causal,
    title = "Causal Decomposition of {LLM} Agent Failure via Oracle-State Intervention",
    author = "Jia, Leqi and Saadat, Muhammad and Wong, Marlin and Venkatesh, Adithya and Nijjer, Kiran",
    booktitle = "Proceedings of the Second Workshop for Research on Agent Language Models (REALM 2026)",
    month = oct,
    year = "2026",
    address = "Budapest, Hungary",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2026.realm-1.6/",
    pages = "68--85",
}
```

## License

MIT
