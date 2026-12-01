"""
3D diagrams, step 2 (2026-12-01): proper cubes and database cylinders.

For a diagram whose host has data-3d, the renderer draws every box as a cube (the card is the
front face, with a top face and a side face in the box's colour) and every node marked db:1 as a
database cylinder. The Sequence view's lane headings get the same shapes. The tilted board from
the first trial is dropped: the solids carry the depth, on a flat grid floor with a soft shadow.
Diagrams without data-3d are drawn exactly as before.

Trial diagram: the AWS reference architecture on /ai-hosting/ (S3 and the vector index are
cylinders).

    python3 scripts/content/2026-12-3d-solids.py
"""
import sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'solid(g,x,y,w,h,db)' in s:
    sys.exit('already applied')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:90]!r}')
    s = s.replace(old, new)

# ---------------------------------------------------------------- renderer
rep("const soft=this.soft=this.host.dataset.theme!=='classic';",
    "const soft=this.soft=this.host.dataset.theme!=='classic';this.d3=soft&&this.host.hasAttribute('data-3d');")

# solid(): a cube (top and side faces behind the card) or a cylinder; returns the height the
# cylinder's top takes, so the label can sit below it.
rep("  softNode(g,n){const {x,y,w,h}=n;",
    "  solid(g,x,y,w,h,db){if(db){const ry=Math.min(10,h/5);sv('path',{d:`M${x},${y+ry} L${x},${y+h-ry} A${w/2},${ry} 0 0 0 ${x+w},${y+h-ry} L${x+w},${y+ry} A${w/2},${ry} 0 0 1 ${x},${y+ry} z`,class:'sc cyl'},g);sv('ellipse',{cx:x+w/2,cy:y+ry,rx:w/2,ry,class:'cyl-t'},g);return ry*2;}\n"
    "    const dx=14,dy=10;sv('polygon',{points:`${x},${y} ${x+dx},${y-dy} ${x+w+dx},${y-dy} ${x+w},${y}`,class:'cb-t'},g);sv('polygon',{points:`${x+w},${y} ${x+w+dx},${y-dy} ${x+w+dx},${y+h-dy} ${x+w},${y+h}`,class:'cb-r'},g);return 0;}\n"
    "  softNode(g,n){const {x,y,w,h}=n;")

rep("    sv('rect',{x,y,width:w,height:h,rx:Math.min(12,h/3),class:'sc'},g);\n    const big=h>=64&&w>=140,tile=w>=124&&h>=34;let tx=x+6,tw=w-12;",
    "    const d3=this.d3,cyl=d3&&n.db,top=d3?this.solid(g,x,y,w,h,n.db):0;if(!cyl)sv('rect',{x,y,width:w,height:h,rx:d3?3:Math.min(12,h/3),class:'sc'},g);\n    const big=h>=64&&w>=140,tile=!cyl&&w>=124&&h>=34;let tx=x+6,tw=w-12;")
rep("const fo=sv('foreignObject',{x:tx,y:y+3,width:tw,height:h-6},g);",
    "const fo=sv('foreignObject',{x:tx,y:y+3+top,width:tw,height:h-6-top},g);")

# Sequence view: lane headings as cubes and cylinders too
rep("      sv('rect',{x:X[l.id]-laneW/2+6,y:6,width:laneW-12,height:48,rx:10,class:this.soft?'sc':''},g);const fo=sv('foreignObject',{x:X[l.id]-laneW/2+6,y:6,width:laneW-12,height:48},g);",
    "      const lx=X[l.id]-laneW/2+6,lw=laneW-12-(this.d3?14:0),cy=this.d3&&l.db,ly=cy?6:this.d3?14:6,lh=cy?50:this.d3?40:48,ltop=this.d3?this.solid(g,lx,ly,lw,lh,l.db):0;if(!(this.d3&&l.db))sv('rect',{x:lx,y:ly,width:lw,height:lh,rx:this.d3?3:10,class:this.soft?'sc':''},g);const fo=sv('foreignObject',{x:lx,y:ly+ltop,width:lw,height:lh-ltop},g);")

# ---------------------------------------------------------------- styles: replace the trial's tilt and fake thickness
OLD = (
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
NEW = (
    "\n/* 3D diagrams (data-3d on the host): boxes are cubes, data stores are cylinders, on a grid floor */"
    "\n[data-3d] .svgbox>svg.fsvg{border-radius:16px;"
    "background:radial-gradient(circle at 1px 1px,color-mix(in srgb,var(--blue) 26%,transparent) 1.2px,transparent 0) 0 0/24px 24px,"
    "linear-gradient(180deg,color-mix(in srgb,var(--blue) 3%,transparent),color-mix(in srgb,var(--blue) 9%,transparent))}"
    "\n[data-3d] .fsvg .node rect.sc,[data-3d] .fsvg.soft .node.on rect.sc{filter:none}"
    "\n[data-3d] .fsvg g.node{filter:drop-shadow(0 12px 10px rgba(15,23,42,.2));transition:transform .2s ease}"
    "\n[data-3d] .fsvg g.node:hover,[data-3d] .fsvg g.node.on,[data-3d] .fsvg g.node.sel{transform:translateY(-4px)}"
    "\n[data-3d] .fsvg .cb-t{fill:color-mix(in srgb,var(--c) 34%,var(--sfcard));stroke:color-mix(in srgb,var(--c) 60%,var(--sfline));stroke-width:1.2;stroke-linejoin:round}"
    "\n[data-3d] .fsvg .cb-r{fill:color-mix(in srgb,var(--c) 66%,var(--sfcard));stroke:color-mix(in srgb,var(--c) 75%,#0b1020);stroke-width:1.2;stroke-linejoin:round}"
    "\n[data-3d] .fsvg .node path.sc{fill:var(--sfcard);stroke:color-mix(in srgb,var(--c) 60%,var(--sfline));stroke-width:1.4}"
    "\n[data-3d] .fsvg .cyl-t{fill:color-mix(in srgb,var(--c) 34%,var(--sfcard));stroke:color-mix(in srgb,var(--c) 70%,var(--sfline));stroke-width:1.4}"
    "\n[data-3d] .fsvg .node.on .cb-t,[data-3d] .fsvg .node.on .cb-r,[data-3d] .fsvg .node.on path.sc,[data-3d] .fsvg .node.on .cyl-t{stroke:var(--blue);stroke-width:2}"
    "\n@media (prefers-reduced-motion:reduce){[data-3d] .fsvg g.node{transition:none}}"
)
rep(OLD, NEW)

# ---------------------------------------------------------------- the trial diagram: S3 and the vector index are databases
rep("Q('src',165,262,'Amazon S3','documents','gray','Where the source documents and records live.',150,62)",
    "Object.assign(Q('src',165,262,'Amazon S3','documents','gray','Where the source documents and records live.',150,62),{db:1})")
rep("Q('vec',660,262,'OpenSearch Serverless','vector index','purple','The vector (or hybrid) index the agent searches, filtered by what each user may see.',150,62)",
    "Object.assign(Q('vec',660,262,'OpenSearch Serverless','vector index','purple','The vector (or hybrid) index the agent searches, filtered by what each user may see.',150,62),{db:1})")

SRC.write_text(s, encoding='utf-8')
print('applied: cubes and cylinders for data-3d diagrams')
