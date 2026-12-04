"""
Content update (2026-12-04): "Concepts that matter most", supplied by the site owner with sources
(Firecrawl, aoyii, Gaper, VentureBeat, World Economic Forum, Google DeepMind).

- AI landscape: a new section with the eight concepts, each citing its sources and linking to
  the Atlas page that goes deeper.
- Short additions on the topic pages: AgentOps (Agents in production), orchestrated specialists
  (Multi-agent systems), skills shipped with MCP servers (MCP), durable memory (AI agents),
  continual learning (How models are trained), world models (Generative media).

Figures are given as reported by the cited source; they were not checked from this session.

    python3 scripts/content/2026-12-concepts.py
"""
import sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'id="concepts-2026"' in s:
    sys.exit('already applied')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:90]!r}')
    s = s.replace(old, new)

def append_to_section(page_id, html):
    global s
    i = s.index(f'<section id="{page_id}"')
    j = s.index('</section>', i)
    s = s[:j] + html.strip('\n') + '\n' + s[j:]

FC = '<a href="https://www.firecrawl.dev/blog/agentic-ai-trends">Firecrawl</a>'
AO = '<a href="https://www.aoyii.com/ai-trends-2026/">aoyii</a>'
GA = '<a href="https://gaper.io/agentic-ai-trends-2026">Gaper</a>'
VB = '<a href="https://venturebeat.com/technology/four-ai-research-trends-enterprise-teams-should-watch-in-2026">VentureBeat</a>'
WEF = '<a href="https://www.weforum.org/stories/artificial-intelligence/world-models-help-ai-navigate-physical-world/">World Economic Forum</a>'
DM = '<a href="https://deepmind.google/blog/">Google DeepMind</a>'

append_to_section('ai-landscape', f'''
  <h2 id="concepts-2026">Concepts that matter most (late 2026)</h2>
  <p>Eight ideas shaping what gets built now, from agents in production to research that will reach products next.</p>
  <div class="grid g2">
    <div class="card"><span class="tag" style="color:var(--green)">1 · Production</span><h3>Agents in production, with AgentOps around them</h3><p>Most deployments are real but still limited. Dynatrace reports that half of agentic projects run in production for narrow uses and 23% run enterprise-wide; BCG estimates agents now deliver 22% of AI value, up from 17% a year earlier. The focus has moved to failure handling: monitoring, guardrails, rollback and audit tooling built for autonomous systems. See <a href="#agent-runtime">Agents in production</a>.</p><p class="muted" style="margin:0;font-size:12.5px">Sources: {FC}, {AO}</p></div>
    <div class="card"><span class="tag" style="color:var(--blue)">2 · Architecture</span><h3>Orchestrated specialists, not swarms</h3><p>The pattern that works in production is a few narrowly scoped agents, coordinated by an orchestrator, with clear handoffs between them. See <a href="#agent-swarms">Multi-agent systems</a>.</p><p class="muted" style="margin:0;font-size:12.5px">Source: {GA}</p></div>
    <div class="card"><span class="tag" style="color:var(--purple)">3 · Protocols</span><h3>Protocols and skills</h3><p>MCP and A2A have become the standard way to connect agents to tools and to each other. The newest MCP change: servers can ship with their own skills, so an agent knows how to use a server's tools without inferring it from the tool descriptions alone. See <a href="#mcp">MCP</a> and <a href="#a2a">A2A</a>.</p><p class="muted" style="margin:0;font-size:12.5px">Source: {FC}</p></div>
    <div class="card"><span class="tag" style="color:var(--teal)">4 · Memory</span><h3>Durable memory and context engineering</h3><p>Agents now keep customer history and state across sessions instead of packing everything into one huge prompt. See <a href="#context-retrieval">Context retrieval across stores</a> and <a href="#prompt-advanced">Advanced prompting &amp; context</a>.</p><p class="muted" style="margin:0;font-size:12.5px">Source: {GA}</p></div>
    <div class="card"><span class="tag" style="color:var(--orange)">5 · Research</span><h3>Continual learning</h3><p>The aim is for models to learn new knowledge and skills without wiping out what they already know, a problem called <b>catastrophic forgetting</b>. It complements the short-term memory that context engineering gives agents. See <a href="#post-training">How models are trained</a>.</p><p class="muted" style="margin:0;font-size:12.5px">Source: {VB}</p></div>
    <div class="card"><span class="tag" style="color:var(--pink)">6 · Research</span><h3>World models</h3><p>The most-hyped research direction right now: models that predict how an environment will respond to an action, so an AI can weigh options before acting. Investors are backing it heavily: Yann LeCun's AMI Labs raised $1.03 billion, and Dealroom counts $3.2 billion raised across the category this year. Google's Genie 4 is now available. See <a href="#gen-media">Generative media</a>.</p><p class="muted" style="margin:0;font-size:12.5px">Sources: {WEF}, {DM}</p></div>
    <div class="card"><span class="tag" style="color:var(--amber)">7 · Science</span><h3>AI doing science</h3><p>Recent Google DeepMind work includes AlphaGenome 2, agents paired with formal verification to find faster quantum algorithms, and Gemini Robotics 2.5. See <a href="#applied-ml">Recommenders, forecasting, vision &amp; robotics</a>.</p><p class="muted" style="margin:0;font-size:12.5px">Source: {DM}</p></div>
    <div class="card"><span class="tag" style="color:var(--gray)">8 · Products</span><h3>Vertical agents</h3><p>Narrow, task-specific agents are beating general-purpose ones on specialized work: a smaller tool set, domain data and a clear definition of done make them easier to evaluate and trust. See <a href="#agent-catalog">Agent catalog</a> and <a href="#industry">Industry use cases</a>.</p></div>
  </div>
  <p class="muted" style="font-size:13px">Figures as reported by the sources named on each card; check the originals before quoting them. For the longer view, see <a href="#roadmaps">AI roadmaps</a> and <a href="#changes">What's new</a>.</p>
''')

# Agents in production: AgentOps
append_to_section('agent-runtime', f'''
  <h2>AgentOps: running agents in production</h2>
  <p>Most agent deployments are real but still limited: Dynatrace reports that half of agentic projects run in production for narrow uses and 23% run enterprise-wide, and BCG estimates agents now deliver 22% of AI value, up from 17% a year earlier ({FC}, {AO}). The work has moved from building agents to handling their failures.</p>
  <div class="grid g2">
    <div class="card"><h3>Monitoring</h3><p>Trace every run: steps, tool calls, tokens, cost and outcome. Alert on loops, cost spikes and rising failure rates. See <a href="#llmops">ADLC &amp; LLMOps</a>.</p></div>
    <div class="card"><h3>Guardrails</h3><p>Limits on what an agent may do, checks on what goes in and out, and approval for risky actions. See <a href="#guardrails">AI guardrails</a> and <a href="#hitl-controls">Human-in-the-loop controls</a>.</p></div>
    <div class="card"><h3>Rollback</h3><p>Make actions reversible where possible, keep the previous version of anything an agent changes, and have a kill switch that hands work back to people.</p></div>
    <div class="card"><h3>Audit</h3><p>An immutable record of each decision: prompt, data, tools and output, replayable after an incident. See <a href="#agent-evals">Agent evaluation</a>.</p></div>
  </div>
''')

# Multi-agent systems: orchestrated specialists
rep('  <h2>Measuring a swarm</h2>', f'''  <div class="callout"><b>What works in production:</b> a few narrowly scoped agents, coordinated by an orchestrator, with clear handoffs between them, rather than open-ended swarms ({GA}). See <a href="#orchestrator">Orchestrators &amp; specialized agents</a> below.</div>
  <h2>Measuring a swarm</h2>''')

# MCP: skills shipped with servers
rep('''  <h2>Governance</h2>
  <div class="card"><p style="margin:0">MCP is an open standard.''', f'''  <h2>MCP with skills</h2>
  <div class="card"><p style="margin:0">MCP and A2A have become the standard way to connect agents to tools and to each other. The newest MCP change is that servers can ship with their own <b>skills</b>: instructions on how to use the server's tools well, so an agent doesn't have to work it out from the tool descriptions alone ({FC}). See <a href="#prompt-skills">Prompt vs Project vs Skill</a>.</p></div>
  <h2>Governance</h2>
  <div class="card"><p style="margin:0">MCP is an open standard.''')

# AI agents: durable memory
rep('<div id="agent-anatomy" class="merged"><hr class="mg-hr">', f'''<div class="callout"><b>Durable memory:</b> production agents now keep customer history and state across sessions instead of packing everything into one huge prompt ({GA}). Store facts and progress outside the model and retrieve what each step needs. See <a href="#context-retrieval">Context retrieval across stores</a>.</div>
<div id="agent-anatomy" class="merged"><hr class="mg-hr">''')

# How models are trained: continual learning
rep('or keep knowledge outside the model with RAG and memory.</p></div>',
    f'or keep knowledge outside the model with RAG and memory. Continual learning is one of the research trends enterprise teams are watching: it complements the short-term memory that context engineering gives agents ({VB}).</p></div>')

# Generative media: world models
rep("They're used to train and test robots and autonomous systems in simulation.</p></div>",
    f"They're used to train and test robots and autonomous systems in simulation, and let an AI weigh options before it acts. It's the most-hyped research direction now: Yann LeCun's AMI Labs raised $1.03 billion, Dealroom counts $3.2 billion raised across the category this year, and Google's Genie 4 is available ({WEF}, {DM}).</p></div>")

rep("'ai-landscape':['2026-11-20','Landscape and named products'],", "")  # replaced by the newer entry below
rep("const REVIEW={", "const REVIEW={'ai-landscape':['2026-12-04','Concepts that matter most: adoption figures, protocols, research directions'],")
rep("const CHANGES=[", "const CHANGES=[{v:'31',d:'2026-12-04',t:'Concepts that matter most',items:['AI landscape: eight concepts shaping late 2026 (agents in production with AgentOps, orchestrated specialists, protocols and skills, durable memory, continual learning, world models, AI doing science, vertical agents), with sources','Agents in production: AgentOps (monitoring, guardrails, rollback, audit) with adoption figures','Updates on Multi-agent systems, MCP, AI agents, How models are trained and Generative media']},")

SRC.write_text(s, encoding='utf-8')
print('applied: concepts that matter most')
