# Local AI Dev Key Security Checklist (Preventing Uncapped Bill Drain)

Recent dev-tooling attacks (such as **CVE-2026-140097**, where exposed local Vite `--host` dev servers are exploited to harvest local Claude Code, Codex, and Gemini CLI credentials) highlight a painful reality:

**Never store uncapped master OpenAI, Anthropic, or Google billing keys inside local `.env` files or IDE configs.**

## 4-Step Defense for Solo Devs & 2–10 Person Teams

1. **Patch local dev servers & kill public bindings**
   - Avoid running `vite --host 0.0.0.0` on untrusted networks; keep local dev servers bound to `localhost` behind a VPN/tunnel when remote testing is required.
2. **Isolate keys per IDE, project, and CI runner**
   - Never reuse one master key across Cursor, Cline, n8n, staging, and production.
3. **Enforce hard per-key spend caps**
   - Issue a `$5`–`$20` quota-capped sub-key for every local dev laptop or agent sandbox via a unified OpenAI-compatible gateway (`https://api.woofapi.com/v1`).
   - If a laptop or dev server is ever compromised, your maximum blast radius is hard-capped to that single sub-key — and you revoke it in one click without touching your main credit card or breaking production.
4. **Rotate leaked tokens immediately & verify live routes**
   - Revoke any exposed CLI tokens, audit usage logs, and monitor live route health at https://woofapi.com/service-monitor/.
