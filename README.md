# TractLine MCP Skills & API Examples

Official open-source skills, MCP connection configs, n8n workflows, and runnable API examples for **[TractLine](https://tractlinedata.com)** — a deterministic, SHA-256 hashed commercial development, pre-permit zoning (ULURP, ZBA/BZA, Act 247), and building permit diff ledger covering **NY · PA · NJ · MD · DC**.

- **Remote MCP (Streamable HTTP):** `https://tractlinedata.com/mcp`
- **REST API (1:1 Parity):** `https://tractlinedata.com/v1`
- **Interactive Sandbox & Docs:** https://tractlinedata.com/docs
- **LLM Reference:** https://tractlinedata.com/llms.txt · https://tractlinedata.com/v1/openapi.json
- **Zero-Auth Sandbox:** 25 metered calls/day anonymous + unlimited discovery calls (or mint a free 50/day key at https://tractlinedata.com/docs/quickstart)

---

## 60-Second MCP Setup

### Claude Code
```bash
claude mcp add --transport http tractline https://tractlinedata.com/mcp
```

### Cursor / Windsurf / Claude Desktop (`mcp.json`)
```json
{
  "mcpServers": {
    "tractline": {
      "url": "https://tractlinedata.com/mcp"
    }
  }
}
```

### Install the Agent Skill
Copy `skills/tractline-cre-research/SKILL.md` into your agent's skills directory (`.claude/skills/`, `.cursor/skills/`, or `~/.gemini/antigravity/skills/`).

---

## Available MCP Tools (1:1 with `/v1/*`)

| MCP Tool | REST Endpoint | Quota | Purpose |
| --- | --- | --- | --- |
| `search_filings` | `GET /v1/search` | Metered | Filter commercial permits, ZBA/BZA appeals, ULURP & Act 247 plans |
| `resolve_property` | `GET /v1/resolve` | Metered | Resolve street address, docket #, or parcel/BBL/OPA/SSL ID |
| `get_filing` | `GET /v1/filings/{id}` | Metered | Full dossier, SHA-256 hash, official portal links & diff history |
| `list_diffs` | `GET /v1/diffs` | Metered | Daily item-level `Before -> After` status & scope transitions |
| `discover_coverage` | `GET /v1/discover/coverage` | Free | Live counties/states + upcoming expansion waves |
| `discover_sources` | `GET /v1/discover/sources` | Free | All 17 official government feeds, hosts & latest SHA-256 hashes |
| `get_filters` | `GET /v1/discover/filters` | Free | Exact valid values & counts for states, counties, series, types |
| `request_jurisdiction` | `POST /v1/requests/jurisdiction` | Metered | Log a county/city request into TractLine's collector backlog |

---

## Live Official Corridor Feeds (17 Feeds · 5 Jurisdictions)
- **NY:** NYC DOB NOW Commercial Filings, NYC DCP ZAP / ULURP Zoning Projects, Buffalo Commercial Permits, Rochester Planning Projects
- **PA:** Philadelphia L&I Commercial Permits, Philadelphia ZBA Appeals, Philadelphia PCPC & Civic Design Review, Montgomery County Act 247 (62 munis), Chester County Act 247 (73 munis), Pittsburgh PLI Commercial Permits
- **NJ:** South/Central NJ DCA Commercial Permits (5 counties), NJ Municipal Planning & Zoning Agendas (11 boards)
- **MD:** Baltimore City DHCD Commercial Permits, Montgomery County Commercial Permits, Prince George's County Commercial & Site Concept Plans
- **DC:** Washington, DC DOB Commercial Permits, DC Office of Zoning (BZA & Zoning Commission) Cases

---

## Runnable Examples
- `examples/search-filings.mjs` — Node 22+ zero-dependency search example
- `examples/poll-daily-diffs.py` — Python 3 stdlib daily diff poller
- `examples/n8n-daily-diffs-workflow.json` — Importable n8n daily webhook workflow

## License
MIT — Maintained by [InterfaceDelta, Inc.](https://interfacedelta.com). Not affiliated with any government agency.
