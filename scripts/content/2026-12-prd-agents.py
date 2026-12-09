"""
Content update (2026-12-09), from five infographics the site owner supplied. Two were already
covered ("AI agents need tools" on /tool-call/, "How to build an AI agent" and its platform table
on /build-agent/), so only three are added:

- New page /ai-prd/: AI PRD template, the 4D method (Discovery, Design, Develop, Deploy), with
  what to write in each section, Atlas links and a copyable Markdown template. AI-specific
  fields added: cost and latency budget, fallback, human oversight, data rights.
- /build-agent/: "From request to result" (request -> agent -> tools -> data -> action ->
  result) with a diagram.
- /build-agent/: "Build reliable Claude agents", a seven-layer blueprint, each layer mapped to
  the Claude feature that delivers it and the Atlas page that goes deeper.

    python3 scripts/content/2026-12-prd-agents.py
"""
import re, sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'id="ai-prd"' in s:
    sys.exit('already applied')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:90]!r}')
    s = s.replace(old, new)

def after_section(page_id, html):
    global s
    i = s.index(f'<section id="{page_id}"')
    j = s.index('</section>', i) + len('</section>')
    s = s[:j] + '\n' + html.strip('\n') + s[j:]

def nav_after(page_id, new_id, color, label):
    global s
    m = re.search(r'<li><a href="#' + re.escape(page_id) + r'"[^\n]*?</a></li>', s)
    line_start = s.rfind('\n', 0, m.start()) + 1
    li = f'<li><a href="#{new_id}" style="--c:var(--{color})" title="{label}"><i></i>{label}</a></li>'
    s = s[:m.end()] + '\n' + s[line_start:m.start()] + li + s[m.end():]

TEMPLATE = '''# AI PRD: {Product or feature name}
Owner: {name} · Status: Draft · Last updated: {date}

## 1. DISCOVERY
### Business value map
- Market attractiveness: {size, growth, urgency}
- Business model: {how this makes or saves money}
- Differentiators: {why us, why now}
### Feature value map
- Customers: {who pays}
- End users: {who uses it}
- Current products or services: {what exists today}
### User value map
- Target persona: {who, context, skills}
- Current-state journey: {steps today}
- Pain points: {top 3, with evidence}
- AI opportunities: {where AI removes a pain point}
### AI solution hypothesis
- Ideas considered: {list}
- Chosen idea and why (impact x feasibility): {one}
- Why AI, and not rules or a workflow: {reason}

## 2. DESIGN
### UX flows and wireframes
- Future-state workflow: {steps}
- Wireframes: {link}
### Prototype
- AI interactions: {what the AI does, what the user does}
- Launch scope: {in, out}
### Master prompt (initial)
- Tone and personality: {}
- Input structure: {}
- System instructions: {}
- Examples: {}
- Output format: {}
### Evaluation criteria and test plan
- Quality bar: {measurable targets}
- Typical, edge and negative cases: {how many of each}

## 3. DEVELOP
### Model selection and justification
- Model and effort or size: {}
- Capabilities and limitations: {}
- Cost and latency budget: {per request, per month}
- Fallback model: {}
### Input specification
| Field | Required | Type | Source |
### Output evaluation checklist
- Objective criteria: {format, accuracy, citations}
- Subjective criteria: {tone, helpfulness}
### Master prompt (final)
- Version: {n} · Changes since initial: {}
### Data preparation and RAG
- Sources and owners: {}
- Cleaning and structuring: {}
- Chunking, embedding, retrieval, access control: {}
### Evaluation set
- Typical / edge / negative examples: {counts, location}
### Test results
- Manual review: {findings}
- Automated evaluation: {scores vs bar}
### Edge cases and iterations
- Issues found and changes made: {}
### Automated evaluation
- Method: {code checks, LLM judge, human sample}
- Frequency: {every change, nightly}

## 4. DEPLOY
### Operational readiness
- Technical: {monitoring, rate limits, fallback, rollback}
- Organizational: {owners, on-call, training}
### Launch and rollout
- Approach: {pilot group, percentage rollout}
- Scale readiness: {quotas, capacity}
### Go-to-market
- Training and marketing assets: {}
- Stakeholder and internal comms: {}
### Legal, privacy and risk
- Data and privacy: {personal data, retention, residency}
- Policy and compliance: {regulations, AI Act risk class}
- Human oversight: {what needs approval}
### Success metrics
- User and business metrics: {}
- AI metrics: {quality, latency, cost per task}
### Support and feedback
- Support channels: {}
- Feedback workflow: {how feedback reaches the eval set}
### Monitoring and continuous improvement
- Monitoring approach: {dashboards, alerts}
- Ongoing improvement: {review cadence, retraining or prompt updates}
'''

def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

PRD = f'''
<section id="ai-prd" hidden style="--accent:var(--blue)">
  <span class="kicker">Applied AI · Product management</span>
  <h1>AI PRD template: the 4D method</h1>
  <p class="lead">A product requirements document for an AI feature has to cover what a normal PRD covers, plus the things that make AI different: the prompt, the data, how quality is measured and how the system is watched after launch. The 4D method splits it into four phases: <b>Discovery</b>, <b>Design</b>, <b>Develop</b> and <b>Deploy</b>. Walk the phases, then copy the template.</p>
  <div data-flow="aiprd" data-theme="soft"></div>
  <h2>1 · Discovery</h2>
  <div class="card tablewrap"><table>
    <tr><th>Section</th><th>What to write</th><th>Tip</th></tr>
    <tr><td><b>Business value map</b></td><td>Market attractiveness, business model, differentiators</td><td>State the money: revenue gained or cost saved, with the assumptions. See <a href="#usecase-roi">Use-case ROI</a></td></tr>
    <tr><td><b>Feature value map</b></td><td>Customers, end users, current products or services (existing products only)</td><td>Separate who pays from who uses</td></tr>
    <tr><td><b>User value map</b></td><td>Target persona, current-state journey, pain points, AI opportunities</td><td>Base pain points on interviews or data, not guesses</td></tr>
    <tr><td><b>AI solution hypothesis</b></td><td>Diverge: generate ideas. Converge: rank by impact and feasibility, pick one</td><td>Say why AI beats rules or a fixed workflow here. See <a href="#agent-spectrum">Automation vs agents</a></td></tr>
  </table></div>
  <h2>2 · Design</h2>
  <div class="card tablewrap"><table>
    <tr><th>Section</th><th>What to write</th><th>Tip</th></tr>
    <tr><td><b>UX flows &amp; wireframes</b></td><td>Future-state workflow; wireframes (for example in Excalidraw)</td><td>Show where the user checks or corrects the AI</td></tr>
    <tr><td><b>Prototype screens</b></td><td>AI interactions; launch scope (for example built with a prototyping tool such as Lovable)</td><td>Put a working prototype in front of users before writing code</td></tr>
    <tr><td><b>Master prompt: initial</b></td><td>Tone and personality, input structure, system instructions, examples, output format</td><td>See <a href="#prompt-eng">Prompt engineering guide</a></td></tr>
    <tr><td><b>Evaluation criteria &amp; test plan</b></td><td>Quality benchmarks; typical, edge and negative cases</td><td>Write the quality bar before you build, so it can't drift. See <a href="#evalhub">Eval Hub</a></td></tr>
  </table></div>
  <h2>3 · Develop</h2>
  <div class="card tablewrap"><table>
    <tr><th>Section</th><th>What to write</th><th>Tip</th></tr>
    <tr><td><b>AI model selection &amp; justification</b></td><td>Capabilities, limitations, integration</td><td>Add a cost and latency budget and a fallback model. See <a href="#model-selection">Model selection</a></td></tr>
    <tr><td><b>Input specification table</b></td><td>Required and optional fields</td><td>Include where each field comes from and its type</td></tr>
    <tr><td><b>Output evaluation checklist</b></td><td>Objective and subjective criteria</td><td>Use structured outputs where a machine reads the result</td></tr>
    <tr><td><b>Master prompt: final</b></td><td>Prompt version 1, prompt iterations</td><td>Keep prompts in version control with the eval scores of each version</td></tr>
    <tr><td><b>Data preparation &amp; RAG</b></td><td>Data sources; cleaning and structuring; chunk, embed and retrieve</td><td>Filter retrieval by the user's permissions. See <a href="#rag">RAG</a> and <a href="#data-readiness">Data readiness</a></td></tr>
    <tr><td><b>Evaluation set</b></td><td>Typical examples; edge and negative cases</td><td>Start with 50 to 200 real cases, then grow from production failures</td></tr>
    <tr><td><b>Test data &amp; review results</b></td><td>Manual review; automated evaluation</td><td>See <a href="#llm-judge">LLM as a judge</a></td></tr>
    <tr><td><b>Handle edge cases &amp; iterate</b></td><td>Edge-case identification; updates and adjustments</td><td>Every fix adds a case to the eval set</td></tr>
    <tr><td><b>Automate evaluation</b></td><td>Evaluation method and frequency</td><td>Run on every prompt or model change, and block releases that regress</td></tr>
  </table></div>
  <h2>4 · Deploy</h2>
  <div class="card tablewrap"><table>
    <tr><th>Section</th><th>What to write</th><th>Tip</th></tr>
    <tr><td><b>Operational readiness</b></td><td>Technical and organizational readiness</td><td>Monitoring, rate limits, fallback and rollback; named owners. See <a href="#llmops">ADLC &amp; LLMOps</a></td></tr>
    <tr><td><b>Launch &amp; rollout strategy</b></td><td>Launch approach; scale readiness</td><td>Pilot group first, then a percentage rollout</td></tr>
    <tr><td><b>Go-to-market plan</b></td><td>Marketing and training assets; stakeholder and internal comms</td><td>Teach users what the AI can't do, not only what it can</td></tr>
    <tr><td><b>Legal, privacy &amp; risk</b></td><td>Data and privacy; policy and compliance</td><td>Add the risk tier and human oversight. See <a href="#ai-compliance">Responsible AI &amp; compliance</a> and <a href="#hitl-controls">Human-in-the-loop controls</a></td></tr>
    <tr><td><b>Success metrics</b></td><td>User and business metrics; AI metrics</td><td>Measure cost per completed task, not per request. See <a href="#ai-value">AI value &amp; KPIs</a></td></tr>
    <tr><td><b>User support &amp; feedback</b></td><td>Support channels; feedback workflow</td><td>Route thumbs-down feedback into the eval set</td></tr>
    <tr><td><b>Monitoring &amp; continuous improvement</b></td><td>Monitoring approach; ongoing improvement</td><td>Watch quality, cost and drift, with alerts. See <a href="#agent-runtime">Agents in production</a></td></tr>
  </table></div>
  <h2>Copy the template</h2>
  <div class="card"><div class="ctlrow" style="margin-top:0"><h3 style="margin:0">AI PRD in Markdown</h3><button class="b" id="prdCopy" type="button" style="margin-left:auto">Copy template</button></div>
  <pre class="code" id="prdTpl" style="max-height:520px">{esc(TEMPLATE)}</pre></div>
  <div class="callout">The fields not in the original template (cost and latency budget, fallback model, human oversight, why AI rather than rules) are the ones reviewers ask about most often for AI features. For customer-facing proposals, see the <a href="#proposal">Proposal builder</a>; for career context, the <a href="#pm-map">AI PM learning map</a>.</div>
  <p class="muted" style="font-size:13px">Adapted from the "AI PRD Template, 4D method" infographic (Product Faculty). The tips and the added fields are this site's.</p>
</section>'''

after_section('pm-map', PRD)
nav_after('pm-map', 'ai-prd', 'blue', 'AI PRD template (4D)')

# How to build an AI agent: request to result + reliable Claude agents
BUILD = '''  <h2>From request to result</h2>
  <p>Every agent workflow has the same six stages. The agent understands the request, plans, chooses tools, acts, checks what happened and returns a result.</p>
  <div data-flow="reqresult" data-theme="soft"></div>
  <div class="card tablewrap"><table>
    <tr><th>Stage</th><th>What happens</th><th>Examples</th></tr>
    <tr><td><b>Request</b></td><td>A task, question or command</td><td>"Summarize this report", "Find the relevant data", "Send me an email", "Run this workflow"</td></tr>
    <tr><td><b>Agent</b></td><td>Understands, plans, chooses tools, acts, monitors, returns</td><td>The model in a loop. See <a href="#agents">AI agents</a></td></tr>
    <tr><td><b>Tools</b></td><td>Extend what it can do</td><td>APIs, web and knowledge search, email, webhooks, custom functions, SQL; code (Python) or a workflow tool (n8n). See <a href="#tool-call">Agent tools</a></td></tr>
    <tr><td><b>Data</b></td><td>Read or store what it needs to keep context</td><td>User data, documents, knowledge base, application data, logs and history</td></tr>
    <tr><td><b>Action</b></td><td>Change something in the world</td><td>Send a message, update records, trigger a workflow, generate content, call a service. Risky actions need approval: see <a href="#hitl-controls">Human-in-the-loop controls</a></td></tr>
    <tr><td><b>Result</b></td><td>Close the loop with the user</td><td>An answer or summary, updated information, a completed task, a confirmation</td></tr>
  </table></div>
  <h2>Build reliable Claude agents</h2>
  <p>Seven layers take an agent from a good demo to a dependable system. Each layer maps to Claude features that provide it.</p>
  <div class="card tablewrap"><table>
    <tr><th>Layer</th><th>Practices</th><th>In Claude</th><th>Go deeper</th></tr>
    <tr><td><b>1 · Foundation stack</b></td><td>The model reasons and acts; tools and systems connect through MCP; memory keeps work consistent; reusable instructions automate the rest</td><td>Claude models; MCP connectors; memory; skills; system prompts; subagents</td><td><a href="#mcp">MCP</a> · <a href="#prompt-skills">Prompt vs Project vs Skill</a></td></tr>
    <tr><td><b>2 · Agent architecture</b></td><td>Plan, execute, improve; tool integrations; workflow orchestration; human approvals; knowledge retrieval</td><td>Tool use; the Claude Agent SDK; Managed Agents; permission settings for approvals</td><td><a href="#agents">AI agents</a> · <a href="#workflows">Workflows &amp; patterns</a></td></tr>
    <tr><td><b>3 · Workflow design</b></td><td>Plan before executing; break tasks into steps; validate every result; retry and recover when something fails</td><td>Plan mode in Claude Code; structured outputs to validate results; SDK retries</td><td><a href="#patterns">Harness engineering</a> · <a href="#automation-pipelines">Automation pipelines</a></td></tr>
    <tr><td><b>4 · Manage context</b></td><td>Keep prompts clean; summarize long conversations; load only the context needed; save reusable instructions</td><td>Prompt caching; compaction; context editing; skills loaded only when relevant</td><td><a href="#prompt-advanced">Advanced prompting &amp; context</a> · <a href="#context-retrieval">Context retrieval</a></td></tr>
    <tr><td><b>5 · Monitor &amp; scale</b></td><td>Log every action; monitor performance; track token use; reuse workflows; build smaller, focused agents</td><td>Usage and cost reporting; OpenTelemetry tracing; subagents for focused work</td><td><a href="#llmops">ADLC &amp; LLMOps</a> · <a href="#agent-runtime">AgentOps</a></td></tr>
    <tr><td><b>6 · Production ready</b></td><td>Secure authentication; permission control; human approvals; enterprise integrations; performance tuning</td><td>Workload identity; tool permissions and hooks; effort levels and model choice for speed and cost</td><td><a href="#guardrails">AI guardrails</a> · <a href="#ai-hosting">AI hosting</a></td></tr>
    <tr><td><b>7 · Prevent failures</b></td><td>Set safe limits; handle errors properly; restrict risky actions; build reliable systems</td><td>Task budgets and step limits; refusal handling and fallbacks; hooks that block risky commands</td><td><a href="#hitl-controls">Human-in-the-loop controls</a> · <a href="#agent-evals">Agent evaluation</a></td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Where agents are heading next: persistent memory, agents collaborating with each other, and longer autonomous workflows. Each makes layers 5 to 7 matter more. Adapted from the "Build an AI agent workflow" (BigiByte) and "Build reliable Claude AI agents (2026)" infographics; the Claude feature mapping is this site's.</p>
'''
rep('''  <p class="muted" style="font-size:13px">I left out the infographic's model-version column because versions change every few months. Check each product for its current models.</p>
<div id="claude-agent" class="merged">''', '''  <p class="muted" style="font-size:13px">I left out the infographic's model-version column because versions change every few months. Check each product for its current models.</p>
''' + BUILD + '''<div id="claude-agent" class="merged">''')

# Diagrams
DEFS = r"""
DEFS.aiprd={vb:[1000,300],title:'AI PRD: the 4D method',nodes:[Q('dis',10,115,'Discovery','value · hypothesis','pink','Business, feature and user value maps; an AI solution hypothesis ranked by impact and feasibility.',170,70),
 Q('des',220,115,'Design','flows · prompt','amber','Flows and wireframes, prototype screens, the initial master prompt, and the evaluation criteria and test plan.',170,70),
 Q('dev',430,115,'Develop','model · data · evals','green','Model choice, input and output specs, final prompt, data and RAG, evaluation set, test results, iteration, automated evaluation.',170,70),
 Q('dep',640,115,'Deploy','rollout · metrics','blue','Operational readiness, rollout, go-to-market, legal and risk, success metrics, support and monitoring.',170,70),
 Q('imp',850,115,'Improve','monitor · feedback','purple','Production feedback and failures flow back into the evaluation set and the prompt.',140,70)],
 edges:[E('dis','des'),E('des','dev'),E('dev','dep'),E('dep','imp'),E('imp','dev',{dash:1,curve:-90,l:'new eval cases'})],
 steps:[{title:'Discovery',n:['dis'],t:'Is it worth solving, for whom, and why AI?'},{title:'Design',e:['dis>des'],t:'Flows, prototype, first prompt, and the quality bar written down.'},{title:'Develop',e:['des>dev'],t:'Model, data, prompt and an evaluation set that gates every change.'},{title:'Deploy',e:['dev>dep'],t:'Readiness, rollout, risk, metrics and support.'},{title:'Improve',e:['dep>imp','imp>dev'],t:'Monitoring and feedback turn into new evaluation cases.'}]};
DEFS.reqresult={vb:[1000,340],title:'From request to result',nodes:[Q('rq',10,150,'Request','task · question','gray','What the user asks for.',140,70),
 Q('ag',250,150,'Agent','plan · decide','purple','Understands, plans, chooses tools, acts, monitors and returns a result.',140,70),
 Q('tl',445,150,'Tools','APIs · SQL · code','blue','APIs, search, email, webhooks, custom functions, SQL, Python, workflow tools.',140,70),
 Q('db',445,20,'Data','docs · records','teal','User data, documents, knowledge base, application data, logs and history.',150,62),
 Q('ac',640,154,'Action','send · update','orange','Send a message, update records, trigger a workflow, generate content.',150,62),
 Object.assign(Q('rs',835,150,'Result','answer · done','green','An answer, updated information, a completed task or a confirmation.',140,70),{badge:'check'})],
 edges:[E('rq','ag'),E('ag','tl'),E('tl','db',{bi:1}),E('tl','ac'),E('ac','rs'),E('ag','rq',{dash:1,curve:-80,l:'clarify'})],
 steps:[{title:'Request',n:['rq'],t:'A task, a question or a command.'},{title:'Agent',e:['rq>ag'],t:'Understand, plan and choose tools.'},{title:'Tools',e:['ag>tl'],t:'Extend what the agent can do.'},{title:'Data',e:['tl>db'],t:'Read and store what keeps it informed.'},{title:'Action',e:['tl>ac'],t:'Change something, with approval for risky actions.'},{title:'Result',e:['ac>rs'],t:'Close the loop with the user.'}]};
""".strip('\n') + '\n'
rep('DEFS.idp={', DEFS + 'DEFS.idp={')

# Copy button
rep('/* governance calc */', r"""/* AI PRD template copy */
(function(){const b=document.getElementById('prdCopy');if(!b)return;b.onclick=async()=>{try{await navigator.clipboard.writeText(document.getElementById('prdTpl').textContent);b.textContent='Copied ✓';}catch(e){b.textContent='Select the text';}setTimeout(()=>b.textContent='Copy template',2000);};})();
/* governance calc */""")

# Glossary, changelog
NEW_TERMS = r"""['AI PRD','biz',1,'A product requirements document for an AI feature: the usual sections plus the prompt, the data, the evaluation plan and post-launch monitoring.','d','ai-prd'],
"""
i = s.index('const AC=[')
j = s.index('\n];', i)
s = s[:j] + '\n' + NEW_TERMS.rstrip('\n').rstrip(',') + ',' + s[j:]
rep("const CHANGES=[", "const CHANGES=[{v:'32',d:'2026-12-09',t:'AI PRD template and reliable agents',items:['New page: AI PRD template, the 4D method (Discovery, Design, Develop, Deploy), with a copyable Markdown template','How to build an AI agent: from request to result, and a seven-layer blueprint for reliable Claude agents mapped to Claude features']},")

SRC.write_text(s, encoding='utf-8')
print('applied: AI PRD page, two build-agent sections')
