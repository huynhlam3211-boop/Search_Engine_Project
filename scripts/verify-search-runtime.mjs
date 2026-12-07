// Real HTTP checks plus a one-time, offline corpus comparison; never runs in production.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import { gunzipSync } from 'node:zlib';

const normalize = (s = '') => (s ?? '').normalize('NFC').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
const corpus = JSON.parse(fs.readFileSync('backend/data/crawled-multi.json', 'utf8'));
const captured = JSON.parse(gunzipSync(fs.readFileSync('docs/search-debug/api-after-full.json.gz')));
async function search(q, page = 1, size = 10) {
  const url = new URL('http://localhost:8080/api/search');
  Object.entries({ q, page, size }).forEach(([key, value]) => url.searchParams.set(key, value));
  const response = await fetch(url);
  assert.equal(response.status, 200);
  return response.json();
}
const checks = [];
for (const { response: debug } of captured.results) {
  const q = debug.query;
  const live = await search(q);
  assert.deepEqual(live.results, debug.results, 'normal and debug ranking differ');
  assert.equal(live.diagnostics, undefined);
  const all = await search(q, 1, 100);
  assert.deepEqual(live.results, all.results.slice(0, 10), 'page size changes ranking');
  const page2 = await search(q, 2, 10);
  assert.deepEqual(page2.results, all.results.slice(10, 20), 'pagination changes ranking');
  const eligible = debug.diagnostics.documents.filter(d => d.eligible);
  eligible.sort((a, b) => b.scores.tier - a.scores.tier || b.scores.fieldScore - a.scores.fieldScore
    || b.scores.qualityScore - a.scores.qualityScore || a.docId - b.docId);
  assert.deepEqual(all.results.map(r => r.url), eligible.slice(0, 100).map(r => r.url), 'API differs from full-candidate tier order');
  const titleMatches = corpus.filter(d => (` ${normalize(d.title)} `).includes(` ${normalize(q)} `));
  const relevantIds = new Set(debug.diagnostics.documents.filter(d => d.eligible).map(d => d.url));
  for (const doc of titleMatches) assert(relevantIds.has(doc.url), `title phrase was discarded: ${doc.url}`);
  const nfd = await search(q.toUpperCase().normalize('NFD'));
  assert.deepEqual(nfd.results, live.results, 'NFC/NFD or case normalization differs');
  const folded = normalize(q).normalize('NFD').replace(/\p{M}/gu, '').replace(/đ/g, 'd');
  const accentless = await search(folded);
  assert(accentless.results.length > 0, 'unaccented query loses accented pages');
  checks.push({ query: q, candidates: live.totalResults, titlePhraseDocuments: titleMatches.length,
    allTitlePhraseDocumentsEligible: true, normalDebugOrderIdentical: true, paginationVerified: true,
    fullCandidateRankingVerified: true, unicodeVerified: true, unaccentedQuery: folded,
    unaccentedTopTitle: accentless.results[0]?.title, topTitle: live.results[0]?.title });
}
const constrainedUrl = new URL('http://localhost:8080/api/search');
constrainedUrl.searchParams.set('q', '"bóng đá" site:vietnamnet.vn');
constrainedUrl.searchParams.set('debug', 'true');
const constrained = await (await fetch(constrainedUrl)).json();
assert(constrained.results.every(d => new URL(d.url).hostname.endsWith('vietnamnet.vn')));
assert(constrained.diagnostics.documents.some(d => d.excludedReason === 'site filter'));
fs.writeFileSync('docs/search-debug/runtime-verification.json', JSON.stringify({ checks,
  constrainedQuery: { query: constrained.query, before: constrained.diagnostics.candidateCountBeforeFiltering,
    after: constrained.diagnostics.candidateCountAfterFiltering, results: constrained.results,
    excludedExamples: constrained.diagnostics.documents.filter(d => !d.eligible).slice(0, 3) } }, null, 2));
console.log(JSON.stringify(checks, null, 2));
