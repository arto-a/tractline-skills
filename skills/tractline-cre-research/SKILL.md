---
name: tractline-cre-research
description: Research commercial real estate permits, pre-permit zoning appeals (ULURP, ZBA/BZA, Act 247), and daily status diffs across NY, PA, NJ, MD, and DC using TractLine's MCP server or REST API with mandatory primary-source citations.
---

# TractLine Commercial Development & Zoning Research Skill

Use this skill whenever the user asks about commercial construction permits, pre-permit zoning applications, ULURP/ZBA/BZA/Act 247 dockets, parcel history, or recent development status changes in **NY, PA, NJ, MD, or DC**.

## Connection
- **MCP Endpoint (Streamable HTTP):** `https://tractlinedata.com/mcp`
- **REST Base URL:** `https://tractlinedata.com/v1`

## Mandatory 3-Step Research Protocol
1. **Verify Coverage & Filter Values First (Free / Unmetered):**
   - Call `discover_coverage` (`GET /v1/discover/coverage`) if unsure whether a target city or county is live.
   - Call `get_filters` (`GET /v1/discover/filters?state=...`) to inspect exact county names, series IDs, and `filing_type` values before querying.
2. **Search or Resolve Deterministically:**
   - For broad market scans (e.g., warehouses, multifamily, hospital expansions, ULURP rezonings), call `search_filings` (`GET /v1/search`) with structured filters (`state`, `county`, `filing_type`, `min_sqft`, `min_cost_usd`, `sort`).
   - For a specific street address, docket number, or parcel/BBL/OPA/SSL ID, call `resolve_property` (`GET /v1/resolve`).
   - For recent status transitions, call `list_diffs` (`GET /v1/diffs`).
3. **Pull Full Dossier & Cite Verbatim Sources:**
   - Call `get_filing` (`GET /v1/filings/{id}`) for top results to retrieve complete `Before -> After` diff history and SHA-256 snapshot provenance.
   - Always include both `citation.source_url` (official government portal) and `citation.dossier_url` (TractLine dossier) for every cited filing.
   - Never extrapolate or fabricate zoning approvals, square footage, owner names, or dates that are not verbatim in the API/MCP payload.
   - If a requested jurisdiction is not live yet, offer to call `request_jurisdiction` (`POST /v1/requests/jurisdiction`) to log it into TractLine's collector backlog.
