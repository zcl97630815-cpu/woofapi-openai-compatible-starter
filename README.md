# WoofAPI OpenAI-Compatible Starter (Cursor, Cline, Roo Code & n8n Failover Kit)

Production-ready Python, Node.js, and **n8n multi-model failover templates**, plus 60-second setup guides for **Cursor, Cline, Roo Code, Cherry Studio, LobeChat & Dify**, local key-isolation security checklists, and a browser workflow-cost calculator.

- **Website**: https://woofapi.com
- **API Base URL**: `https://api.woofapi.com/v1`
- **Public Live Status Monitor**: https://woofapi.com/service-monitor/
- **Infinite Canvas Studio**: https://studio.woofapi.com
- **Referral & Partner Program**: https://woofapi.com/referral
- **Discord**: https://discord.gg/H2QCew8ETW | **Telegram**: https://t.me/woofapi

---

## Why Small AI Teams Use One Unified Gateway

WoofAPI is backed by enterprise cloud-channel volume procurement (including Volcengine and multi-cloud wholesale capacity) and already powers production AI workflows for cross-border commerce and software teams:

- **Security First (Quota-Capped Sub-Keys)**: Issue isolated, spend-capped sub-keys per IDE or project with 1-click revoke — never expose uncapped master credit-card keys in local `.env` files ([read the local dev key security checklist](guides/capped-key-dev-security.md)).
- **Cost-Effective Multi-Model Routing**: 1 OpenAI-compatible endpoint (`https://api.woofapi.com/v1`) across GPT, Claude, Gemini, and open-weight models — zero SDK rewrites when models retire or hit `429`/`503`. Selected routes can be up to about 95% below the corresponding official input price in specific comparisons (actual savings vary by model, route, and input/output mix).
- **Pure Pay-As-You-Go · Starting from $1 Minimum Top-Up**: No monthly subscription lock-in or seat minimums — start benchmarking real production requests from just **$1 minimum top-up**.
- **Transparent Live Observability**: Check live route health before deploying at [woofapi.com/service-monitor](https://woofapi.com/service-monitor/).

---

## What's Inside

| Asset | Purpose | Link |
|---|---|---|
| **n8n Multi-Model Failover Template** | Ready-to-import JSON workflow that auto-swaps models on `429`/`503` | [`templates/n8n-multi-model-failover-agent.json`](templates/n8n-multi-model-failover-agent.json) |
| **IDE & Agent 60-Second Setup Guide** | Cursor, Cline, Roo Code, n8n, Dify, Cherry Studio & LobeChat | [`guides/cursor-cline-roocode-setup.md`](guides/cursor-cline-roocode-setup.md) |
| **Local Dev Key Security Checklist** | Hard-capped sub-keys to limit blast radius (e.g., exposed dev servers / CVE-2026-140097) | [`guides/capped-key-dev-security.md`](guides/capped-key-dev-security.md) |
| **1-Click White-Label AI Gateway Guide** | Launch your own branded multi-model API sub-site for agency clients & communities | [`guides/white-label-ai-gateway-for-agencies.md`](guides/white-label-ai-gateway-for-agencies.md) |
| **Live Browser Cost Calculator** | Measure real cost per successful workflow (including retries) | https://zcl97630815-cpu.github.io/woofapi-openai-compatible-starter/ |
| **30-Minute Migration Checklist** | Streaming, tool calls, 429 retries, P95 latency & rollout steps | https://zcl97630815-cpu.github.io/woofapi-openai-compatible-starter/openai-compatible-api-migration.html |
| **Python & Node.js Starters** | Minimal runnable OpenAI SDK examples | [`python/chat.py`](python/chat.py) · [`node/chat.mjs`](node/chat.mjs) |

---

## Quick Start (Python / Node.js)

Never commit API keys. All examples read keys from environment variables.

### Python
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

export WOOFAPI_API_KEY="your-capped-sub-key"
export WOOFAPI_MODEL="your-model-name"
python python/chat.py
```

### Node.js
```bash
npm install
export WOOFAPI_API_KEY="your-capped-sub-key"
export WOOFAPI_MODEL="your-model-name"
npm run chat
```

### Calculate Real Cost Per Successful Workflow
```bash
python tools/workflow_cost.py --total-cost 18 --successful 82 --attempted 100 --retries 34
```

---

## Pricing Note

Selected routes can be up to about 95% below the corresponding official input price in specific comparisons. Actual savings vary by model, route, and input/output mix. Always check current rates and benchmark a representative non-critical workflow before migrating production.

## Disclosure & License

Maintained by the WoofAPI team (`support@woofapi.com`) for developers evaluating OpenAI-compatible multi-model routing. Released under the **MIT License**.
