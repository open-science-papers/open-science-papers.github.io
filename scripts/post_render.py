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
 'about.html': ('pt-sobre.html','About OSP','Sobre o OSP'),
 'collections.html': ('pt-colecoes.html','Collections','Coleções'),
 'resources.html': ('pt-recursos.html','Resources','Recursos'),
 'policies.html': ('pt.html','Policies','Políticas editoriais'),
 'board.html': ('pt-conselho.html','Editorial Board','Conselho Editorial'),
}
reverse = {v[0]:(k,v[1],v[2]) for k,v in pairs.items()}
for p in sorted(docs.glob('*.html')):
 if p.name not in reverse: continue
 s=p.read_text(encoding='utf8')
 if 'data-osp-localized="pt-BR"' in s: continue
 m=re.search(r'<nav class="navbar\b.*?</nav>',s,re.S)
 assert m,p
 nav=m.group()
 left,right=nav.split('<ul class="navbar-nav navbar-nav-scroll ms-auto">',1)
 for en,(pt,el,pl) in pairs.items():
  left=left.replace('href="./'+en+'"','href="./'+pt+'"')
  left=left.replace('>'+el+'</span>','>'+pl+'</span>')
 left=left.replace('>About</span>','>Sobre</span>')
 for pt,(en,el,pl) in reverse.items():
  right=right.replace('href="./'+pt+'"','href="./'+en+'"')
  # Replace the label at each linked item, not every identical text.
  pat=r'(href="\./'+re.escape(en)+r'">\s*<span class="dropdown-text">)[^<]*(</span>)'
  right=re.sub(pat,lambda m:m.group(1)+el+m.group(2),right)
 right=right.replace('>Português</span>','>English</span>')
 left=re.sub(r'[ \t]+$', '',left,flags=re.M)
 nav=left+'<ul class="navbar-nav navbar-nav-scroll ms-auto">'+right
 nav=nav.replace('<nav class="navbar','<nav data-osp-localized="pt-BR" class="navbar',1)
 s=s[:m.start()]+nav+s[m.end():]
 s=s.replace('>Contact</a></p>','>Contato</a></p>')
 p.write_text(s,encoding='utf8',newline='\n')
