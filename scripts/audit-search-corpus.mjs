// Offline only. Never imported by the search server.
import fs from 'node:fs';
import path from 'node:path';
import { inflateSync } from 'node:zlib';

const normalize = (s = '') => (s ?? '').normalize('NFC').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
const contains = (s, q) => (` ${normalize(s)} `).includes(` ${q} `);
const query = normalize(process.argv[2] || 'bóng đá');
const files = process.argv.slice(3);
const reports = [];
for (const file of files) {
  const data = JSON.parse(fs.readFileSync(file, 'utf8'));
  const docs = Array.isArray(data) ? data : Object.values(data.documents || {});
  const counts = { title: 0, description: 0, body: 0 };
  const samples = { title: [], description: [], body: [] };
  const domains = {};
  const missing = { title: 0, description: 0, body: 0, url: 0 };
  for (const doc of docs) {
    let body = doc.bodyText;
    if (!body && data.bodyTexts?.[doc.docId]) body = inflateSync(Buffer.from(data.bodyTexts[doc.docId], 'base64')).toString('utf8');
    let host;
    try { host = new URL(doc.url).hostname.replace(/^www\./, ''); } catch { host = '(invalid)'; }
    domains[host] = (domains[host] || 0) + 1;
    for (const [field, text] of Object.entries({ title: doc.title, description: doc.metaDescription, body })) {
      if (!text) missing[field]++;
      if (contains(text, query)) {
        counts[field]++;
        if (samples[field].length < 5) samples[field].push({ title: doc.title, url: doc.url });
      }
    }
    if (!doc.url) missing.url++;
  }
  reports.push({ file, version: data.version, query, documents: docs.length,
    indexedDocuments: data.documents ? docs.length : null, uniqueDomains: Object.keys(domains).length,
    domains, counts, missing, samples });
}
fs.mkdirSync('docs/search-debug', { recursive: true });
fs.writeFileSync('docs/search-debug/corpus-audit.json', JSON.stringify(reports, null, 2));
console.log(JSON.stringify(reports.map(({ samples, ...r }) => r), null, 2));
