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

# Localize Quarto's global navbar and footer for Portuguese pages.
# The English navbar remains the shared source. Transform only generated navigation.
from html import escape
pairs = {
 'index.html': ('pt-inicio.html','Home','Início'),
 'preprints.html': ('pt-preprints.html','Preprints','Preprints'),
 'publications.html': ('pt-publicacoes.html','Publications','Publicações'),
 'authors.html': ('pt-autores.html','For Authors','Para autores'),
 'statistics.html': ('pt-estatisticas.html','Statistics','Estatísticas'),
 'about.html': ('pt-sobre.html','About OpenSci','Sobre o OpenSci'),
 'collections.html': ('pt-colecoes.html','Collections','Coleções'),
 'resources.html': ('pt-recursos.html','Resources','Recursos'),
 'policies.html': ('pt.html','Policies','Políticas editoriais'),
 'board.html': ('pt-conselho.html','Editorial Board','Conselho Editorial'),
}
reverse = {v[0]:(k,v[1],v[2]) for k,v in pairs.items()}
# A direct native link switches to the corresponding page, without JS/dropdown.
for p in sorted(docs.glob('*.html')):
 if p.name not in pairs and p.name not in reverse: continue
 s=p.read_text(encoding='utf8')
 m=re.search(r'<nav\b[^>]*class="navbar\b.*?</nav>',s,re.S)
 assert m,p
 nav=m.group()
 pt=p.name in reverse
 if pt and 'data-osp-localized="pt-BR"' not in nav:
  left,right=nav.split('<ul class="navbar-nav navbar-nav-scroll ms-auto">',1)
  for en,(dest,el,pl) in pairs.items():
   left=left.replace('href="./'+en+'"','href="./'+dest+'"')
   left=left.replace('>'+el+'</span>','>'+pl+'</span>')
  left=left.replace('>About</span>','>Sobre</span>')
  left=re.sub(r'[ \t]+$', '',left,flags=re.M)
  nav=left+'<ul class="navbar-nav navbar-nav-scroll ms-auto">'+right
  nav=nav.replace('<nav class="navbar','<nav data-osp-localized="pt-BR" class="navbar',1)
 target=reverse[p.name][0] if pt else pairs[p.name][0]
 label='English' if pt else 'Português'
 lang='en' if pt else 'pt-BR'
 link='<ul class="navbar-nav navbar-nav-scroll ms-auto">\n<li class="nav-item"><a class="nav-link osp-lang-switch" href="./'+target+'" lang="'+lang+'" hreflang="'+lang+'"><span class="menu-text">'+label+'</span></a></li>\n</ul>'
 nav,n=re.subn(r'<ul class="navbar-nav navbar-nav-scroll ms-auto">.*?</ul>',lambda _:link,nav,count=1,flags=re.S)
 assert n==1,p
 s=s[:m.start()]+nav+s[m.end():]
 if pt:s=s.replace('>Contact</a></p>','>Contato</a></p>')
 p.write_text(s,encoding='utf8',newline='\n')

# Quarto emits trailing spaces in the 404 navbar; keep the generated diff clean.
p=docs/'404.html'
s=p.read_text(encoding='utf8')
s=re.sub(r'(<a class="nav-link" href="/pt-inicio.html">)[ \t]+$',r'\1',s,flags=re.M)
p.write_text(s,encoding='utf8',newline='\n')

# Search-engine language alternates and a keyboard shortcut to main content.
for p in sorted(docs.glob('*.html')):
 if p.name not in pairs and p.name not in reverse: continue
 s=p.read_text(encoding='utf8')
 pt=p.name in reverse
 en=reverse[p.name][0] if pt else p.name
 other=p.name if pt else pairs[p.name][0]
 if 'rel="alternate" hreflang="pt-BR"' not in s:
  tags='\n'.join('<link rel="alternate" hreflang="'+lang+'" href="'+base+name+'">' for lang,name in [('en','' if en=='index.html' else en),('pt-BR',other),('x-default','' if en=='index.html' else en)])
  s=s.replace('</head>',tags+'\n</head>',1)
 if 'class="osp-skip-link"' not in s:
  m=re.search(r'<main\b[^>]*id="([^"]+)"',s)
  assert m,p
  label='Ir para o conteúdo' if pt else 'Skip to content'
  s=re.sub(r'(<body\b[^>]*>)',lambda m:m.group(1)+'\n<a class="osp-skip-link" href="#'+re.search(r'<main\b[^>]*id="([^"]+)"',s).group(1)+'">'+label+'</a>',s,count=1)
 s=re.sub(r'(<main\b(?![^>]*\btabindex=)[^>]*id="quarto-document-content")',r'\1 tabindex="-1"',s,count=1)
 s=s.replace('aria-controls="navbarCollapse" role="menu"','aria-controls="navbarCollapse"')
 p.write_text(s,encoding='utf8',newline='\n')
