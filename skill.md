---
name: globoo-ai-payout-firewall
version: 3.9.1
description: Deterministic ~0.04ms 6-layer pre-execution payout guardrail and MCP stdio server for AI agents.
homepage: https://globooai.com
repository: https://github.com/owaisla390-ui/globoo-ai-guardrail-quickstart
---

# GLOBOO AI Agent Skill

Use `globoo_evaluate_payout` before executing any Stripe, wire, SEPA, ACH, or ERP payout tool call.

## Endpoints & Documentation
- Live Sandbox: https://globooai.com
- Technical Docs: https://globooai.com/docs/
- API & MCP Spec: https://globooai.com/api/
- Public Evaluation Endpoint: https://lkqkmloytntwyxozokrd.supabase.co/functions/v1/evaluate-payout
- 
- MCP Stdio Repository (MIT): https://github.com/owaisla390-ui/globoo-ai-guardrail-quickstart

## Tool Parameters (`globoo_evaluate_payout`)
- `transaction_id` (string): Unique idempotency key (`tx_...`)
- `amount` (string): Strict ASCII decimal string (e.g. `"2500.00"`)
- `recipient_iban` (string): ISO-13616 Mod-97 validated IBAN
- `memo` (string): NFKC-filtered payment description
- `agent_id` (string, optional): Scoped agent delegation identity
  
