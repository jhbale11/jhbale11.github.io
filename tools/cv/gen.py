"""Build the downloadable CV PDF from the site's publication data.

    cd tools/cv && python3 gen.py && tectonic -X compile cv.tex && cp cv.pdf ../../public/cv/Junghwan_Kim_CV.pdf

Publications come from src/content/publications/*.md; add a short venue line to V for each new paper.
Everything else (header, education, honors, experience, teaching, skills) lives in cv.tmpl.tex.
"""
import yaml, glob, os, re, sys
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
pubs = []
for f in glob.glob(f'{REPO}/src/content/publications/*.md'):
    d = yaml.safe_load(open(f).read().split('---')[1]); d['slug'] = os.path.basename(f)[:-3]; pubs.append(d)
pubs.sort(key=lambda d: (-d['year'], d.get('order', 0)))

def tex(s):
    s = s.replace('\\', r'\textbackslash{}')
    for a, b in (('&', r'\&'), ('%', r'\%'), ('#', r'\#'), ('_', r'\_'), ('$', r'\$')):
        s = s.replace(a, b)
    s = re.sub(r'"([^"]*)"', r'``\1' + "''", s)
    s = s.replace('–', '--').replace('—', '---').replace('…', r'\ldots{}')
    return s

def isko(n): return bool(re.search('[가-힣]', n))
def short(n):
    if isko(n) or n == '외': return n
    parts = n.split(); return ' '.join(p[0] + '.' for p in parts[:-1]) + ' ' + parts[-1]
def authors(d):
    out = []
    for a in d['authors']:
        n = a['name']
        s = r'\me{' + n + '}' if a.get('me') else tex(short(n))
        if a.get('equal'): s += r'$^\dagger$'
        out.append(s)
    return ', '.join(out)

UIST = 'Annual ACM Symp.\\ on User Interface Software and Technology'
V = {
  'patchwork': r'\emph{Proc.\ 2027 CHI Conf.\ on Human Factors in Computing Systems (CHI)}, 2027. \textbf{(to appear)}',
  'tonecanvas-iui': r'\emph{Proc.\ 32nd Intl.\ Conf.\ on Intelligent User Interfaces (IUI)}, 2027. \textbf{(to appear)}',
  'casesense': r'\emph{Proc.\ 39th ' + UIST + ' (UIST)}, 2026.',
  'tonecanvas': r'\emph{Adjunct Proc.\ 39th ' + UIST + ' (UIST Adjunct)}, 2026. (Poster)',
  'clinic-and-kitchen': r'\emph{Companion of the 2026 ACM Conf.\ on Computer-Supported Cooperative Work and Social Computing (CSCW Companion)}, 2026. (Poster)',
  'co-overcooked': r'\emph{Proc.\ Annual Meeting of the Cognitive Science Society (CogSci)}, 2026. (Oral presentation) \award{Student Travel Award}',
  'debsim': r'\emph{Proc.\ Intl.\ Conf.\ on Intelligent Tutoring Systems (ITS)}, LNCS, Springer, 2026. \award{Best Full Paper Award}',
  'nurses-vibe-coding': r'\emph{Extended Abstracts of the CHI Conf.\ on Human Factors in Computing Systems (CHI EA)}, 2026.',
  'legisflow': r'\emph{Proc.\ 38th ' + UIST + ' (UIST)}, 2025.',
  'ckd-rag-chatbot-rct': r'\emph{Interactive Journal of Medical Research}, 2026. (in press; doi:10.2196/96501)',
  'objects-to-influences': r'\emph{CHI EA}, 2026.',
  'ask-sir-oliver-ingham': r'\emph{CHI EA}, 2025.',
  'i-feel-you-but': r'\emph{CHI EA}, 2025.',
  'bad-apples': r'\emph{arXiv:2611.22342}, 2026.',
  'mas-liteval': r'\emph{arXiv:2506.14199}, 2025.',
  'llmdr': r'\emph{arXiv:2503.00717}, 2025.',
  'hcik2026-cat-to-lat': r'Proc.\ of HCI KOREA 2026, 41--49, 2026.',
  'hcik2025-discourse-markers': r'한국HCI학회 학술대회, 431--437, 2025.',
  'hcik2025-assistive-tech-review': r'한국HCI학회 학술대회, 1343--1349, 2025.',
  'hcik2024-semantic-news': r'한국HCI학회 학술대회, 91--97, 2024.',
}
def entry(d):
    a = authors(d)
    if d['slug'] == 'hcik2025-assistive-tech-review':
        a = ', '.join(a.split(', ')[:5]) + ', 외'
    title = tex(d['title'])
    t = (title + '.') if d['category'] == 'domestic' else r'\textbf{' + title + '}.'
    return r'\pub{' + a + '. ' + t + ' ' + V[d['slug']] + '}'
def block(cat): return '\n'.join(entry(d) for d in pubs if d['category'] == cat)

body = open(os.path.join(os.path.dirname(__file__), 'cv.tmpl.tex')).read()
for k, cat in (('FIRST', 'first-author'), ('CO', 'co-author'), ('PRE', 'preprint'), ('DOM', 'domestic')):
    body = body.replace('%%' + k + '%%', block(cat))
open(os.path.join(os.path.dirname(__file__), 'cv.tex'), 'w').write(body)
missing = [d['slug'] for d in pubs if d['slug'] not in V]
print('pubs', len(pubs), 'missing', missing)
