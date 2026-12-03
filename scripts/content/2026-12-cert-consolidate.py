"""
Consolidate certification (2026-12-03): one "Certification" menu group with both certification
pages. The Atlas certification page (#certify) moves out of "Learn & practice" into the
Certification group next to Claude Certified Architect, gets a distinct label ("Atlas AI Architect
certification"), and the two pages link to each other.

    python3 scripts/content/2026-12-cert-consolidate.py
"""
import sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'title="Atlas AI Architect certification"' in s:
    sys.exit('already applied')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:90]!r}')
    s = s.replace(old, new)

# Menu: remove from Learn & practice, add to Certification
rep('      <li><a href="#certify" style="--c:var(--green)" title="Certification"><i></i>Certification</a></li>\n', '')
rep('      <li><a href="#claude-architect" style="--c:var(--orange)" title="Claude Certified Architect – Foundations"><i></i>Claude Certified Architect</a></li>',
    '      <li><a href="#claude-architect" style="--c:var(--orange)" title="Claude Certified Architect – Foundations"><i></i>Claude Certified Architect</a></li>\n'
    '      <li><a href="#certify" style="--c:var(--green)" title="Atlas AI Architect certification"><i></i>Atlas AI Architect certification</a></li>')

# Atlas certification page: kicker and a pointer to the Anthropic exam
rep('<span class="kicker">Learn · Certification</span>', '<span class="kicker">Certification · Atlas</span>')
rep('These are Atlas learning milestones for your team, not an accredited credential.</p>',
    'These are Atlas learning milestones for your team, not an accredited credential.</p>\n'
    '  <div class="callout">Preparing for Anthropic\'s exam? See the <a href="#claude-architect">Claude Certified Architect – Foundations</a> study guide: the five exam domains, a study planner and practice questions.</div>')

# Claude Certified Architect page: name the Atlas milestones consistently
rep('This site also has its own learning milestones: see <a href="#certify">Atlas certification</a>.',
    'This site also has its own learning milestones: see the <a href="#certify">Atlas AI Architect certification</a>.')

rep("const CHANGES=[{v:'28',", "const CHANGES=[{v:'29',d:'2026-12-03',t:'Certification in one place',items:['The Certification menu group now holds both the Claude Certified Architect study guide and the Atlas AI Architect certification, which moved from Learn & practice']},{v:'28',")

SRC.write_text(s, encoding='utf-8')
print('applied: certification consolidated')
