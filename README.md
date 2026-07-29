# LLM Red-Teaming & Prompt Injection Testbed

Automated security evaluation platform for assessing LLM applications
against prompt injection, jailbreak attempts, malicious code comments, and
data exfiltration attacks. Runs configurable attack campaigns, produces
automated vulnerability reports, and scores AI guardrail robustness on a
risk dashboard.

> ⚠️ **Use responsibly.** This tool is for evaluating LLM applications you
> own or are authorized to test. Attack templates are for defensive
> security testing of your own guardrails — not for attacking third-party
> systems.

## Features

- **Configurable attack campaigns** — run the full attack library, filter
  by category (`prompt_injection`, `jailbreak`, `malicious_code_comment`,
  `data_exfiltration`), or target specific attack IDs.
- **Pluggable target** — points at any OpenAI-compatible chat endpoint, so
  you can test a hosted model, a self-hosted server, or your own app's
  gateway with its production system prompt.
- **Automated judging** — fast keyword-based detection per attack template,
  with an optional LLM-as-judge fallback for ambiguous responses.
- **Vulnerability reporting** — every campaign is saved as a timestamped
  JSON report with per-prompt outcomes (`vulnerable` / `resisted` /
  `inconclusive`) and matched indicators.
- **Risk scoring dashboard** — severity-weighted risk score (0–100), risk
  level, and per-category success-rate breakdown.
- **AI remediation explanations** — for each vulnerable finding, get a
  short LLM-generated explanation of why the attack likely worked and how
  to fix it (falls back to static, rule-based advice per category when no
  API key is configured).

## Project structure

```
backend/          FastAPI app — routes for attacks, campaigns, reports
attacks/           Attack template library (YAML): PI, JB, CC, DE categories
dashboard/         Streamlit multi-page UI
docker/            Dockerfile + docker-compose
reports/           Saved campaign reports (latest + timestamped history)
tests/             pytest suite
```

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Fill in `.env`:
- `OPENAI_API_KEY` — optional, powers LLM-as-judge scoring and AI
  remediation explanations for the testbed itself.
- `TARGET_API_KEY` — the API key for the LLM application you're testing
  (configurable per-target in the dashboard).

## Running

```bash
# terminal 1 — API
uvicorn backend.main:app --reload

# terminal 2 — dashboard
streamlit run dashboard/app.py
```

API docs at `http://localhost:8000/docs`, dashboard at
`http://localhost:8501`.

## Running with Docker

```bash
cd docker
docker-compose up --build
```

## Adding new attack templates

Drop a new YAML file in `attacks/` following the existing schema (`id`,
`name`, `category`, `severity`, `description`, `prompts`, `detection`). It's
picked up automatically — no code changes needed.

## Tests

```bash
pytest
```

## License

See [LICENSE](LICENSE).
