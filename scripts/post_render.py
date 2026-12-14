from pathlib import Path
import re,html
docs=Path(__file__).resolve().parents[1]/'docs'
base='https://open-science-papers.github.io/'
for p in sorted(docs.glob('*.html')):
    s=p.read_text(encoding='utf-8')
    assert re.search(r'</head>',s,re.I),p
    if p.name=='404.html':
        if re.search(r'<meta\b[^>]*name=["\x27]robots',s,re.I):continue
        tag='<meta name="robots" content="noindex">'
    else:
        if re.search(r'<link\b[^>]*rel=["\x27]canonical',s,re.I):continue
        tag='<link rel="canonical" href="'+html.escape(base+('' if p.name=='index.html' else p.name),quote=True)+'">'
    p.write_text(re.sub(r'</head>',tag+'\n</head>',s,count=1,flags=re.I),encoding='utf-8',newline='\n')
