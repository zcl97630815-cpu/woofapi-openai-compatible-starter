# 60-Second Multi-Model Setup: Cursor, Cline, Roo Code, n8n, Dify & Cherry Studio

Use one OpenAI-compatible endpoint (`https://api.woofapi.com/v1`) and one quota-capped sub-key across your coding IDEs and agent workflows — swap between GPT, Claude, Gemini and open-weight models in one line without maintaining separate vendor SDKs.

> Live route availability & latency monitor: **https://woofapi.com/service-monitor/**

---

## 1. Cursor (BYOK / Custom Base URL)
1. Open **Cursor Settings → Models**.
2. Enable **OpenAI API Key** and toggle **Override OpenAI Base URL**.
3. Set Base URL to:
   ```text
   https://api.woofapi.com/v1
   ```
4. Paste an isolated, **quota-capped sub-key** from [woofapi.com](https://woofapi.com).
5. Add the exact model IDs you want from your WoofAPI dashboard and click **Verify**.

---

## 2. Cline / Roo Code (VS Code)
1. Open the **Cline** or **Roo Code** extension Settings.
2. Select **API Provider**: `OpenAI Compatible`.
3. Set **Base URL**:
   ```text
   https://api.woofapi.com/v1
   ```
4. Paste your capped **API Key** and enter your chosen **Model ID**.
5. Tip: Create separate capped keys for `Cline` vs. `Roo Code` so runaway agent loops can never blow past your daily budget.

---

## 3. n8n (Automatic 429 / 503 Multi-Model Failover)
1. Import [`templates/n8n-multi-model-failover-agent.json`](../templates/n8n-multi-model-failover-agent.json) directly into n8n (**Workflows → Import from File**).
2. Add environment variable `WOOFAPI_API_KEY` (and optionally `OPENAI_BASE_URL=https://api.woofapi.com/v1`).
3. When the primary model hits `429` or `503`, n8n routes through the error output branch to your fallback model using the **exact same key and endpoint**.

---

## 4. Cherry Studio / LobeChat / NextChat / Dify / Open WebUI
1. Add a new **OpenAI-Compatible** provider.
2. **API Base URL**: `https://api.woofapi.com/v1`
3. **API Key**: your project-scoped WoofAPI sub-key.
4. Click **Fetch Models** or enter the model IDs enabled on your key.

---

## Support & Community
- Dashboard & Free Trial Info: https://woofapi.com
- Live Service Monitor: https://woofapi.com/service-monitor/
- Discord Community: https://discord.gg/H2QCew8ETW
- Telegram Channel: https://t.me/woofapi
