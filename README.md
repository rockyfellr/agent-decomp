# agent-decomp

[![ACL Anthology](https://img.shields.io/badge/ACL_Anthology-REALM_2026-ED1C24)](https://aclanthology.org/2026.realm-1.6/)
[![PDF](https://img.shields.io/badge/PDF-paper-b31b1b?logo=adobeacrobatreader&logoColor=white)](https://aclanthology.org/2026.realm-1.6.pdf)
[![NeurIPS 2026](https://img.shields.io/badge/NeurIPS_2026-workshop_poster-5B2C8D)](https://neurips.cc/virtual/2026/loc/sydney/172976)

Code for **Causal Decomposition of LLM Agent Failure via Oracle-State Intervention** (REALM 2026, and a poster at the NeurIPS 2026 workshop *Who Verifies the Agents?*).

When a long-horizon agent fails, the usual explanation is context: the history got too long, the important parts got buried, so compress it, filter it, retrieve better. We wanted to test that directly. At the step where a WebArena agent goes wrong, we throw away its history, give it a ground-truth structured state written by a separate oracle model, and let it keep going. If context was the problem, it should recover.

Mostly it doesn't. Across 420 failed trajectories from Qwen3.5-27B and GPT-5.2, swapping in oracle context after the failure recovers fewer than 10% of them, and most failures persist even when both the context and the environment are restored. Keeping an oracle state up to date from the start does help (19 to 38% higher success), and its lead over the agent's own self-written state grows with trajectory length. So context matters, but repairing it after the fact rarely saves the run.

![success vs trajectory length](paper/figures/raw_acc_by_length.png)

Success of the plain Qwen3.5-27B agent falls off a cliff once a task takes more than 10 steps.

## what's in here

```
agent/       ReAct and StateAct agents
oracle/      oracle state generation (Claude Sonnet 4.6)
harness/     runs every condition: raw, self-generated state, oracle, env-only, baselines
baselines/   sliding window, observation masking, ACON, AgentDiet, perfect retrieval
annotator/   Gradio app we used to label the critical step t* and the failure cause
scripts/     environment setup, batch runners, and the analysis behind the numbers
webarena/    vendored WebArena browser env and evaluators
```

All model calls go through OpenRouter.

## setup

```sh
conda create -n agent-decomp python=3.11 -y
conda activate agent-decomp
pip install -r requirements.txt
playwright install chromium
```

You also need the WebArena sites running somewhere. We only use Shopping, Shopping Admin, Reddit and GitLab (no Wikipedia or Map), which fits on a 4 vCPU / 16 GB Ubuntu box. On that machine:

```sh
./scripts/setup_webarena.sh <public-ip>   # ~45 GB of images, 30-60 min
./scripts/test_webarena.sh <public-ip>
```

Then make a `.env` in the repo root:

```
OPENROUTER_API_KEY=...
SHOPPING=http://<host>:7770
SHOPPING_ADMIN=http://<host>:7780/admin
REDDIT=http://<host>:9999
GITLAB=http://<host>:8023
```

Login cookies are refreshed automatically at the start of each batch.

## running

Collect trajectories with the base agent (they go to `trajectories/data/`):

```sh
python -m agent.run_batch --sample 50
python -m agent.run_batch --task-ids 0 5 12 156
```

Experiment 1, oracle intervention at t*. This needs the annotations in `annotations/`:

```sh
python scripts/build_tstar_resolved.py
python scripts/generate_tstar_oracles.py
python scripts/run_oracle_baseline.py --mode primary
python scripts/compute_alpha.py
```

Experiment 3 and the baselines all run through the same driver:

```sh
python scripts/run_condition_batch.py --condition self_generated
python scripts/run_condition_batch.py --condition oracle_external
python scripts/run_condition_batch.py --condition acon
```

Conditions are `raw`, `self_generated`, `oracle_external`, `env_only`, `sliding_window`, `observation_masking`, `acon`, `agentdiet` and `perfect_retrieval`. `scripts/run_remaining.sh` runs the whole pipeline end to end and skips anything already on disk.

## citation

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

## license

MIT
