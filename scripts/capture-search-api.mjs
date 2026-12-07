import fs from 'node:fs';
import { gzipSync } from 'node:zlib';
const label = process.argv[2] || 'after';
const queries = ['bóng đá', 'công nghệ', 'trí tuệ nhân tạo', 'kinh tế Việt Nam', 'thời tiết'];
const health = await (await fetch('http://localhost:8080/api/health')).json();
const results = [];
for (const q of queries) {
  const url = new URL('http://localhost:8080/api/search');
  Object.entries({ q, page: 1, size: 10, ...(label === 'after' ? { debug: true } : {}) }).forEach(([k, v]) => url.searchParams.set(k, v));
  const response = await fetch(url);
  if (!response.ok) throw new Error(`${url}: ${response.status}`);
  results.push({ url: url.href, response: await response.json() });
}
fs.mkdirSync('docs/search-debug', { recursive: true });
const capturedAt = new Date().toISOString();
if (label === 'after') fs.writeFileSync(`docs/search-debug/api-${label}-full.json.gz`, gzipSync(JSON.stringify({ capturedAt, health, results })));
const summaries = results.map(({ url, response: r }) => ({ url, response: { ...r,
  diagnostics: r.diagnostics ? { ...r.diagnostics, fieldIndexMatches: undefined,
    documents: r.diagnostics.documents.filter(d => d.returned),
    note: 'Page explanations shown here; complete posting IDs and every candidate explanation are in api-after-full.json.gz' } : undefined } }));
fs.writeFileSync(`docs/search-debug/api-${label}.json`, JSON.stringify({ capturedAt, health, results: summaries }, null, 2));
console.log(JSON.stringify({ health, results: summaries.map(({ response: r }) => ({ query: r.query, total: r.totalResults,
  top: r.results.slice(0, 3).map(({title,url,score})=>({title,url,score})), fieldMatches: r.diagnostics?.fieldIndexMatchCounts,
  before: r.diagnostics?.candidateCountBeforeFiltering, after: r.diagnostics?.candidateCountAfterFiltering })) }, null, 2));
