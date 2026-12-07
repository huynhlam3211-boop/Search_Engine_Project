import pathlib,re
root=pathlib.Path(__file__).resolve().parents[2]
guide=root/'.ua/learning/01-crawling-and-backend.md'
source_root=root/'backend/src/main/java/com/vnsearch'
text=guide.read_text(encoding='utf-8')
def replace(m):
 path,name=m[1].split(':');p=source_root/path
 if not p.exists():raise RuntimeError(f'Missing source {path}')
 source=p.read_text(encoding='utf-8-sig')
 declaration=re.compile(r'(?m)^\s*(?:public|private|protected|static|synchronized)\s+[^\n;={}]*?\b'+re.escape(name)+r'\s*\(')
 found=declaration.search(source)
 if not found:raise RuntimeError(f'Missing method {path}:{name}')
 # Leading whitespace may start before blank lines; anchor at the declaration's name.
 namepos=source.find(name,found.start(),found.end());line=source.count('\n',0,namepos)+1
 return f'[{p.stem}.{name}](<{p.as_posix()}:{line}>)'
text=re.sub(r'\{\{([^}]+)\}\}',replace,text)
guide.write_text(text,encoding='utf-8')
print('Resolved source links; guide words:',len(text.split()))
