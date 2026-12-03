"""
Certification section (2026-12-03): Claude Certified Architect - Foundations study guide.

A new "Certification" menu group (after "Learn & practice", so earlier group positions stay the
same) with one page, /claude-architect/: the five exam domains and their weights, a foundations
primer, a study guide per domain linked to the Atlas pages, a study-hours planner and practice
questions with answers.

Domain weights follow the exam guide as published by study sites (Agentic architecture 27%, Tool
design & MCP 18%, Claude Code 20%, Prompt engineering & structured output 20%, Context
management & reliability 15%); the supplied infographic shows 14% for the last, which makes 99%.
Anthropic's badge page (Credly) describes the audience: solution architects building production
applications with Claude Code, the Claude Agent SDK, the Claude API and MCP. Format, length, fee
and passing score are left to Anthropic's own exam guide.

    python3 scripts/content/2026-12-claude-architect.py
"""
import re, sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'id="claude-architect"' in s:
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

DOMAINS = [  # name, weight, colour
    ('Agentic architecture &amp; orchestration', 27, 'blue'),
    ('Tool design &amp; MCP integration', 18, 'purple'),
    ('Claude Code configuration &amp; workflows', 20, 'green'),
    ('Prompt engineering &amp; structured output', 20, 'orange'),
    ('Context management &amp; reliability', 15, 'teal'),
]
bars = '\n'.join(
    f'    <div class="memrow" style="grid-template-columns:minmax(150px,290px) 1fr 52px"><span>{n}</span><div class="membar" style="width:{w/27*100:.1f}%;background:var(--{c})"></div><b class="mono">{w}%</b></div>'
    for n, w, c in DOMAINS)
conf = '<option value="1">1 · new to it</option><option value="2">2</option><option value="3" selected>3 · some practice</option><option value="4">4</option><option value="5">5 · confident</option>'
planner = '\n'.join(f'      <label>{n} <select id="ccC{i}">{conf}</select></label>' for i, (n, w, c) in enumerate(DOMAINS))

PAGE = f'''
<section id="claude-architect" hidden style="--accent:var(--orange)">
  <span class="kicker">Certification · Anthropic</span>
  <h1>Claude Certified Architect – Foundations</h1>
  <p class="lead">Anthropic's certification for solution architects who design and build production applications with Claude: the <b>Claude API</b>, the <b>Claude Agent SDK</b>, <b>Claude Code</b> and <b>MCP</b>. This page maps everything on the exam to the Atlas pages that teach it: the foundations first, then the five domains in order of weight.</p>
  <div class="card">
    <div class="memrow" style="grid-template-columns:minmax(150px,290px) 1fr 52px"><span><b style="color:var(--green)">Foundations</b></span><div class="membar" style="width:100%;background:var(--green)"></div><b class="mono">base</b></div>
{bars}
    <p class="muted" style="margin:8px 0 0;font-size:13px">Share of exam questions per domain, from the exam guide. Foundations underpin every domain: models, prompts, JSON, tools, the agent loop, MCP and CI.</p>
  </div>
  <div class="callout">An unofficial study map. Check Anthropic's official exam guide for the current format, length, fee, passing score and any changes to the domains before you book.</div>
  <h2>Foundations</h2>
  <div class="grid g2">
    <div class="card"><span class="tag" style="color:var(--green)">Models</span><h3>Pick the model, then the effort</h3><p>The Opus, Sonnet and Haiku tiers trade capability against cost and speed; Fable is the most capable tier. Current models think adaptively: you set an <b>effort</b> level (low to max) instead of a thinking-token budget. Choose the smallest model and effort that meet your quality bar on an eval. See <a href="#model-selection">Model selection</a> and <a href="#reasoning-models">Reasoning models</a>.</p></div>
    <div class="card"><span class="tag" style="color:var(--orange)">Prompts</span><h3>System prompt and messages</h3><p>The system prompt sets role, rules and context; user and assistant turns carry the conversation. Be specific about the task and how it will be judged, separate sections with XML tags, and show examples of the output you want. See <a href="#prompt-eng">Prompt engineering guide</a>.</p></div>
    <div class="card"><span class="tag" style="color:var(--blue)">JSON</span><h3>Structured output</h3><p>For guaranteed schema-valid JSON, use <b>structured outputs</b> (a JSON schema in the request's output settings) or <code>strict</code> tool definitions. Assistant prefill is not supported on current models, so don't rely on it to force a format.</p></div>
    <div class="card"><span class="tag" style="color:var(--purple)">Tools</span><h3>Tools and the agent loop</h3><p>You describe tools with a name, description and JSON schema. Claude answers with <code>tool_use</code> blocks; your code runs them and sends back <code>tool_result</code> blocks; repeat until the stop reason is no longer <code>tool_use</code>. Return all results of one turn in a single message, and mark failures with <code>is_error</code>. See <a href="#tool-call">Agent tools &amp; tool calls</a> and <a href="#agents">AI agents</a>.</p></div>
    <div class="card"><span class="tag" style="color:var(--teal)">MCP</span><h3>Model Context Protocol</h3><p>An open standard that connects hosts (Claude Code, Claude apps, your own app) to servers that offer <b>tools</b>, <b>resources</b> and <b>prompts</b>, over stdio locally or streamable HTTP remotely. See <a href="#mcp">MCP &amp; server roles</a> and <a href="#mcp-protocol">MCP protocol &amp; clients</a>.</p></div>
    <div class="card"><span class="tag" style="color:var(--gray)">CI</span><h3>Claude in the pipeline</h3><p>Claude Code runs without a person in headless mode (<code>claude -p</code>) and in GitHub Actions, for reviews, fixes and checks on every pull request, with permissions and tools locked down for the run. See <a href="#agentic-coding">Agentic coding</a>.</p></div>
  </div>
  <h2>1 · Agentic architecture (27%)</h2>
  <div class="grid g2">
    <div class="card"><h3>What it covers</h3><ul style="margin:0;padding-left:18px"><li>Workflow or agent: use a fixed workflow when the steps are known, an agent when they can't be predicted</li><li>Workflow patterns: prompt chaining, routing, parallelization, orchestrator–workers, evaluator–optimizer</li><li>The agent loop, stop conditions, step and cost limits</li><li>Subagents to keep each context small and focused</li><li>Where the loop runs: Messages API with your own loop or the tool runner, the Claude Agent SDK, or Anthropic-hosted Managed Agents</li><li>Human approval for risky actions</li></ul></div>
    <div class="card"><h3>Watch for</h3><ul style="margin:0;padding-left:18px"><li>Choosing an agent when a workflow would do: more cost, less predictability</li><li>Multi-agent designs without a reason: every hand-off loses context and adds cost</li><li>No limit on steps, time or spend</li></ul><p style="margin:10px 0 0"><b>Study:</b> <a href="#workflows">Workflows &amp; patterns</a> · <a href="#agents">AI agents</a> · <a href="#patterns">Harness engineering</a> · <a href="#agent-swarms">Multi-agent systems</a> · <a href="#build-agent">How to build an agent</a> · <a href="#hitl-controls">Human-in-the-loop controls</a></p></div>
  </div>
  <h2>2 · Tools &amp; MCP (18%)</h2>
  <div class="grid g2">
    <div class="card"><h3>What it covers</h3><ul style="margin:0;padding-left:18px"><li>Tool names and descriptions that say when to use a tool, and when not to</li><li>Input schemas, required fields and <code>strict</code> validation</li><li>A few well-scoped tools beat many overlapping ones; tool search for large tool sets</li><li>Errors returned as results the model can act on; idempotent write tools</li><li>MCP primitives, transports and authentication; choosing between a custom tool and an MCP server</li></ul></div>
    <div class="card"><h3>Watch for</h3><ul style="margin:0;padding-left:18px"><li>Two tools that sound alike: Claude picks the wrong one</li><li>Tool results that dump huge payloads into the context</li><li>Untrusted MCP servers: their tool descriptions reach the model and can steer it</li></ul><p style="margin:10px 0 0"><b>Study:</b> <a href="#tool-call">Agent tools &amp; tool calls</a> · <a href="#mcp">MCP</a> · <a href="#mcp-protocol">MCP protocol &amp; clients</a> · <a href="#ai-security">AI security</a></p></div>
  </div>
  <h2>3 · Claude Code (20%)</h2>
  <div class="grid g2">
    <div class="card"><h3>What it covers</h3><ul style="margin:0;padding-left:18px"><li><code>CLAUDE.md</code> memory files: user, project and local, and what belongs in each</li><li>Settings and permissions: allowed and denied tools and commands, permission modes, plan mode</li><li>Hooks that run on events such as before or after a tool call, to enforce rules</li><li>Subagents, skills and custom slash commands</li><li>Adding MCP servers to a project</li><li>Headless runs and CI (<code>claude -p</code>, GitHub Actions)</li></ul></div>
    <div class="card"><h3>Watch for</h3><ul style="margin:0;padding-left:18px"><li>An instruction in <code>CLAUDE.md</code> is guidance; a <b>hook</b> or a permission rule is enforcement. Use the second for anything that must always happen</li><li>Project settings are shared with the team; personal ones stay local</li><li>Broad permissions in CI</li></ul><p style="margin:10px 0 0"><b>Study:</b> <a href="#agent-kit">Agent dev kit &amp; project structure</a> (hook simulator) · <a href="#agentic-coding">Agentic coding</a> · <a href="#prompt-skills">Prompt vs Project vs Skill</a></p></div>
  </div>
  <h2>4 · Prompts &amp; output (20%)</h2>
  <div class="grid g2">
    <div class="card"><h3>What it covers</h3><ul style="margin:0;padding-left:18px"><li>Clear, specific instructions with the context and the success criteria</li><li>Roles in the system prompt, XML tags for structure, few-shot examples</li><li>Thinking and effort instead of "think step by step"</li><li>Structured outputs and strict tools for machine-readable answers</li><li>Validating outputs and retrying with the error</li><li>Citations to ground answers in documents</li></ul></div>
    <div class="card"><h3>Watch for</h3><ul style="margin:0;padding-left:18px"><li>Parsing free text when a schema would guarantee the shape</li><li>Prompts written for older models: too much scaffolding, ALL-CAPS rules</li><li>Examples that all look alike: the model copies their quirks</li></ul><p style="margin:10px 0 0"><b>Study:</b> <a href="#prompt-eng">Prompt engineering guide</a> · <a href="#prompt-advanced">Advanced prompting &amp; context</a> · <a href="#prompt-debug">Prompt debugger</a> · <a href="#reasoning-models">Reasoning models</a></p></div>
  </div>
  <h2>5 · Context &amp; reliability (15%)</h2>
  <div class="grid g2">
    <div class="card"><h3>What it covers</h3><ul style="margin:0;padding-left:18px"><li>Context windows and token counting</li><li>Prompt caching: a prefix match, so stable content goes first; check the cached-token counts in the usage report</li><li>Long runs: compaction, clearing old tool results, memory outside the context</li><li>RAG or long context</li><li>Errors and limits: retries with backoff, rate limits, overload, refusals and fallbacks</li><li>Evals and tracing to prove it works</li></ul></div>
    <div class="card"><h3>Watch for</h3><ul style="margin:0;padding-left:18px"><li>A timestamp or ID early in the prompt: the cache never hits</li><li>Stuffing everything into the context instead of retrieving what's needed</li><li>No eval set, so a change can't be shown to help</li></ul><p style="margin:10px 0 0"><b>Study:</b> <a href="#optimization">LLM optimization &amp; serving</a> · <a href="#vector-search">Vector search &amp; long context</a> · <a href="#rag">RAG</a> · <a href="#llmops">ADLC &amp; LLMOps</a> · <a href="#agent-evals">Agent evaluation</a></p></div>
  </div>
  <h2>Study planner</h2>
  <p class="muted">How to split your study time: the exam weight of each domain, raised where you feel least confident.</p>
  <div class="card">
    <div class="ctlrow" style="margin-top:0"><label>Hours available <input type="number" id="ccH" value="20" min="1" max="500"></label></div>
    <div class="ctlrow" style="flex-direction:column;align-items:flex-start;gap:8px">
{planner}
    </div>
    <div id="ccOut"></div>
  </div>
  <h2>Practice questions</h2>
  <div class="grid g2">
    <details class="card"><summary><b>1 · Agentic architecture.</b> Every support ticket must be sorted into one of six queues, then get a drafted reply. The steps never change. What design fits best?</summary><p style="margin:10px 0 0"><b>A routing workflow:</b> one call classifies, then a queue-specific prompt drafts the reply. The steps are known in advance, so an autonomous agent adds cost and unpredictability for nothing.</p></details>
    <details class="card"><summary><b>2 · Tools.</b> Claude keeps calling <code>search_orders</code> when it should call <code>search_customers</code>. What do you fix first?</summary><p style="margin:10px 0 0"><b>The tool names and descriptions.</b> Say what each tool is for, when to use it and when not to, with an example input. If the two overlap heavily, merge them into one tool with a clear parameter.</p></details>
    <details class="card"><summary><b>3 · Claude Code.</b> The team wants the linter to run after every edit Claude Code makes, without exception. Where does that go?</summary><p style="margin:10px 0 0"><b>A hook</b> that runs after file-editing tool calls, in the project settings checked into the repository. A line in <code>CLAUDE.md</code> is guidance the model may not follow every time; a hook always runs.</p></details>
    <details class="card"><summary><b>4 · Structured output.</b> A pipeline needs JSON that always matches a schema. What do you use?</summary><p style="margin:10px 0 0"><b>Structured outputs</b> with the JSON schema in the request (or a <code>strict</code> tool). Asking for JSON in the prompt is not a guarantee, and assistant prefill is not supported on current models.</p></details>
    <details class="card"><summary><b>5 · Context.</b> A long agent run reports zero cached input tokens on every request. Most likely cause?</summary><p style="margin:10px 0 0"><b>Something in the prefix changes on every request</b>, such as a timestamp in the system prompt or tools listed in a different order. Caching matches the prefix exactly: keep tools and the system prompt stable and put changing content after them.</p></details>
    <details class="card"><summary><b>6 · Agent loop.</b> One response contains three <code>tool_use</code> blocks. How do you reply?</summary><p style="margin:10px 0 0"><b>Run all three</b> (in parallel if you can) and send all three <code>tool_result</code> blocks back in <b>one</b> user message, each with its matching id. Mark a failed call with <code>is_error</code> rather than dropping it.</p></details>
  </div>
  <p class="muted" style="font-size:13px">Sources: the exam domains and weights from the Claude Certified Architect – Foundations exam guide; the audience from Anthropic's badge description. API details from Anthropic's documentation. This site also has its own learning milestones: see <a href="#certify">Atlas certification</a>.</p>
</section>'''

after_section('certify', PAGE)

# A new menu group after "Learn & practice"
i = s.index('<span class="gname">Learn &amp; practice</span>')
j = s.index('</ul></details></li>', i) + len('</ul></details></li>')
GROUP = ('\n    <li class="grp"><details><summary><span class="gname">Certification</span><span class="cnt"></span><span class="chev">›</span></summary><ul>'
         '\n      <li><a href="#claude-architect" style="--c:var(--orange)" title="Claude Certified Architect – Foundations"><i></i>Claude Certified Architect</a></li>'
         '\n    </ul></details></li>')
s = s[:j] + GROUP + s[j:]

# Study planner
CALC = r"""
/* certification study planner */
(function(){const g=id=>document.getElementById(id);if(!g('ccOut'))return;
 const D=[['Agentic architecture',27,'blue'],['Tool design & MCP',18,'purple'],['Claude Code',20,'green'],['Prompts & structured output',20,'orange'],['Context & reliability',15,'teal']];
 function r(){const H=Math.max(1,+g('ccH').value||20),need=D.map((d,i)=>d[1]*(6-(+g('ccC'+i).value||3))),tot=need.reduce((a,b)=>a+b,0),mx=Math.max(...need);
  g('ccOut').innerHTML=D.map((d,i)=>`<div class="memrow" style="grid-template-columns:minmax(130px,230px) 1fr 70px"><span>${d[0]}</span><div class="membar" style="width:${Math.max(2,need[i]/mx*100)}%;background:var(--${d[2]})"></div><b class="mono">${(H*need[i]/tot).toFixed(1)} h</b></div>`).join('')+
   `<p class="muted" style="margin:8px 0 0;font-size:13px">Exam weight times (6 − your confidence), scaled to ${H} hours. Spend the first hours on the foundations if any of them are new.</p>`;}
 g('ccH').oninput=r;g('ccH').onchange=r;D.forEach((_,i)=>g('ccC'+i).onchange=r);r();})();
"""
rep('/* governance calc */', CALC.strip('\n') + '\n/* governance calc */')

# Calculators index: one more calculator tool
rep('<b>142 calculators</b>: <b>23 calculator tools</b>', '<b>143 calculators</b>: <b>24 calculator tools</b>')
rep("""    <tr><td><b>Decision lab</b></td>""", """    <tr><td><b>Study planner</b></td><td><a href="#claude-architect">Claude Certified Architect</a></td><td>How to split study time across the five exam domains, by weight and confidence</td></tr>
    <tr><td><b>Decision lab</b></td>""")

rep('#hyperscaler-calc select{width:auto;max-width:100%}', '#hyperscaler-calc select,#claude-architect select{width:auto;max-width:100%}')

# Data
rep("'hitl-controls':['euai','rmf','owasp'],", "'hitl-controls':['euai','rmf','owasp'],'claude-architect':['bea','mcp','cc'],")
rep("const REVIEW={", "const REVIEW={'claude-architect':['2026-12-03','Exam domains and weights, Claude Code features, API behaviour'],")
rep("const CHANGES=[", "const CHANGES=[{v:'28',d:'2026-12-03',t:'Certification: Claude Certified Architect',items:['New Certification section with a study guide for Claude Certified Architect – Foundations: the five exam domains and weights, a foundations primer, a study map per domain, a study planner and six practice questions']},")

SRC.write_text(s, encoding='utf-8')
print('applied: Certification section')
