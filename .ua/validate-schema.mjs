import {readFileSync,writeFileSync} from 'node:fs';
import {KnowledgeGraphSchema} from 'file:///C:/Users/ThinkPad/.understand-anything/repo/understand-anything-plugin/packages/core/dist/schema.js';
const graph=JSON.parse(readFileSync(new URL('./intermediate/assembled-graph.json',import.meta.url),'utf8'));
const result=KnowledgeGraphSchema.safeParse(graph);
const report={schemaValid:result.success,issues:result.success?[]:result.error.issues};
writeFileSync(new URL('./schema-validation.json',import.meta.url),JSON.stringify(report,null,2));
console.log(JSON.stringify(report));
if(!result.success)process.exit(1);
