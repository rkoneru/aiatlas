"""
3D diagram trial (2026-12-01): one diagram, the AWS reference architecture on /ai-hosting/,
drawn in 3D in both its Diagram and Sequence views.

CSS only, switched on by a data-3d attribute on the diagram's host: the board tilts back like a
board on a table, with a faint grid floor; every box becomes a raised block with an edge in its
own colour and a shadow; boxes lift on hover and when selected. The drawing code is unchanged, so
clicks, stepping, keyboard use, voice-over and export behave as before. To use it on another
diagram, add data-3d to its host.

    python3 scripts/content/2026-12-3d-trial.py
"""
import sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'data-3d' in s:
    sys.exit('already applied')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:90]!r}')
    s = s.replace(old, new)

CSS = (
    "\n/* 3D diagrams (data-3d on the host): the board tilts back, boxes are raised blocks */"
    "\n[data-3d] .svgbox{perspective:1600px;perspective-origin:50% -20%}"
    "\n[data-3d] .flowbox{overflow:hidden;padding:22px 18px 4px}"
    "\n[data-3d] .svgbox>svg.fsvg{transform:rotateX(28deg);transform-origin:50% 100%;border-radius:16px;"
    "background:radial-gradient(circle at 1px 1px,color-mix(in srgb,var(--blue) 30%,transparent) 1.2px,transparent 0) 0 0/24px 24px,"
    "linear-gradient(180deg,color-mix(in srgb,var(--blue) 4%,transparent),color-mix(in srgb,var(--blue) 10%,transparent));"
    "box-shadow:0 30px 40px -24px rgba(15,23,42,.35)}"
    "\n[data-3d] .seqbox>svg.fsvg{transform:rotateX(16deg)}"
    "\n[data-3d] .fsvg g.node{transition:transform .2s ease}"
    "\n[data-3d] .fsvg g.node:hover,[data-3d] .fsvg g.node.on,[data-3d] .fsvg g.node.sel{transform:translateY(-4px)}"
    "\n[data-3d] .fsvg .node rect.sc,[data-3d] .fsvg.soft .node.on rect.sc{--d3:color-mix(in srgb,var(--c) 72%,#0b1020);"
    "filter:drop-shadow(0 1px 0 var(--d3)) drop-shadow(0 1px 0 var(--d3)) drop-shadow(0 1px 0 var(--d3)) drop-shadow(0 1px 0 var(--d3)) "
    "drop-shadow(0 1px 0 var(--d3)) drop-shadow(0 1px 0 var(--d3)) drop-shadow(0 1px 0 var(--d3)) drop-shadow(0 14px 12px rgba(15,23,42,.26))}"
    "\n[data-3d] .fsvg.soft .node.on rect.sc{--d3:color-mix(in srgb,var(--blue) 80%,#0b1020)}"
    "\n[data-3d] .fsvg .edge{filter:drop-shadow(0 4px 3px rgba(15,23,42,.18))}"
    "\n[data-3d] .fsvg .band rect{filter:drop-shadow(0 3px 0 color-mix(in srgb,var(--blue) 14%,transparent))}"
    "\n@media (max-width:640px){[data-3d] .svgbox>svg.fsvg{transform:rotateX(14deg)}[data-3d] .flowbox{padding:12px 8px 4px}}"
    "\n@media (prefers-reduced-motion:reduce){[data-3d] .fsvg g.node{transition:none}}"
)
anchor = '.svgbox{overflow-x:auto;padding:14px 14px 6px;background:radial-gradient(circle at 1px 1px,var(--line) 1px,transparent 0) 0 0/22px 22px}'
rep(anchor, anchor + CSS)
rep('<div data-flow="ref-aws" data-theme="soft"></div>', '<div data-flow="ref-aws" data-theme="soft" data-3d></div>')

SRC.write_text(s, encoding='utf-8')
print('applied: 3D trial on ref-aws')
