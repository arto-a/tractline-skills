#!/usr/bin/env node
/**
 * Zero-dependency Node 22+ example querying TractLine's commercial filing API.
 * Optional: set TRACTLINE_API_KEY=tl_live_... for 50+/day quota.
 */
const apiKey = process.env.TRACTLINE_API_KEY?.trim();
const state = process.argv[2] || "NY";
const query = process.argv[3] || "rezoning";

const params = new URLSearchParams({
  state,
  q: query,
  limit: "5",
});

const headers = { Accept: "application/json" };
if (apiKey) headers.Authorization = `Bearer ${apiKey}`;

const res = await fetch(`https://tractlinedata.com/v1/search?${params}`, { headers });
if (!res.ok) {
  console.error(`HTTP ${res.status}:`, await res.text());
  process.exit(1);
}

const data = await res.json();
console.log(
  `Found ${data.total} filing(s) in ${state} for "${query}" (showing ${data.results.length}):\n`
);
for (const item of data.results) {
  const f = item.filing;
  console.log(`- [${f.docket_number}] ${f.title}`);
  console.log(`  Location: ${f.municipality}, ${f.county}, ${f.state} | Status: ${f.status}`);
  console.log(`  Dossier:  ${f.citation.dossier_url}`);
  console.log(`  Official: ${f.citation.source_url}\n`);
}
