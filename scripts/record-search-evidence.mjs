import fs from 'node:fs';
import { createHash } from 'node:crypto';

const suites = fs.readdirSync('backend/target/surefire-reports').filter(n => /^TEST-.*\.xml$/.test(n)).map(n => {
  const xml = fs.readFileSync(`backend/target/surefire-reports/${n}`, 'utf8');
  const header = xml.match(/<testsuite\s[^>]+>/)[0];
  const suite = Object.fromEntries(['name','tests','failures','errors','skipped','time'].map(k => [k, header.match(new RegExp(`${k}="([^"]*)"`))?.[1]]));
  // Nested JUnit suites can report a different parent count; count the executed testcase records.
  suite.tests = (xml.match(/<testcase\b/g) || []).length;
  return suite;
});
const totals = { suites: suites.length, tests: 0, failures: 0, errors: 0, skipped: 0 };
for (const suite of suites) for (const key of ['tests','failures','errors','skipped']) totals[key] += Number(suite[key]);
const files = ['backend/target/vnsearch-0.0.1-SNAPSHOT.jar','backend/src/main/java/com/vnsearch/ranking/BM25FScorer.java',
  'backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java','backend/src/main/java/com/vnsearch/query/CandidateResolver.java'];
const fingerprints = files.map(file => ({ file, sha256: createHash('sha256').update(fs.readFileSync(file)).digest('hex'),
  modified: fs.statSync(file).mtime.toISOString() }));
fs.writeFileSync('docs/search-debug/build-and-tests.json', JSON.stringify({ recordedAt: new Date().toISOString(),
  backendCommand: '.\\mvnw.cmd test', totals, suites, fingerprints,
  frontendCommand: 'npm.cmd test -- --run src/renderer/src/lib/searchApi.test.ts', frontendTests: 13,
  frontendBuild: 'npm.cmd run build: passed both TypeScript projects and Electron/Vite production bundles' }, null, 2));
fs.copyFileSync('backend/target/search-runtime.log','docs/search-debug/runtime-after.log');
console.log(JSON.stringify({ totals, fingerprints }, null, 2));
