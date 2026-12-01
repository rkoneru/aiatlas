"""
Calculators index (2026-12-01): one page listing every calculator on the site.

23 calculator tools, and 119 quick formula calculators on 51 pages. The formula list was
taken from the built site on 1 Dec 2026 (every heading with number or slider inputs, minus
playgrounds and simulators that don't calculate a number). Re-check it when calculators are added.

    python3 scripts/content/2026-12-calculators.py
"""
import re, sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'id="calculators"' in s:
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
    li = f'<li><a href="#{new_id}" style="--c:var(--{color})" title="{label}"><i></i>{label}</a></li>'
    line_start = s.rfind('\n', 0, m.start()) + 1
    s = s[:m.end()] + '\n' + s[line_start:m.start()] + li + s[m.end():]

PAGE = '''
<section id="calculators" hidden style="--accent:var(--amber)">
  <span class="kicker">Start here · Reference</span>
  <h1>All calculators</h1>
  <p class="lead">The Atlas has <b>142 calculators</b>: <b>23 calculator tools</b> for planning, budgeting and sizing, and <b>119 quick formula calculators</b> on 51 pages that put a number on one idea, such as cost per request, GPU memory or reliability. Every one runs in your browser; nothing you enter is sent anywhere.</p>
  <h2>Calculator tools</h2>
  <div class="card tablewrap"><table>
    <tr><th>Calculator</th><th>Page</th><th>What it answers</th></tr>
    <tr><td><b>Provisioned throughput or pay-as-you-go</b></td><td><a href="#hyperscaler-calc">Hyperscaler provisioning</a></td><td>How many PTUs, model units or GSUs your peak needs, and whether reserving them beats paying per token</td></tr>
    <tr><td><b>GPUs for a self-hosted model</b></td><td><a href="#hyperscaler-calc">Hyperscaler provisioning</a></td><td>GPUs and servers a model needs for memory and throughput, monthly cost and cost per million tokens</td></tr>
    <tr><td><b>Cloud or on-premises: cost of ownership</b></td><td><a href="#hyperscaler-calc">Hyperscaler provisioning</a></td><td>Three- to five-year cost of renting versus owning GPUs, and the break-even point</td></tr>
    <tr><td><b>LLM cost estimator</b></td><td><a href="#cost">LLM cost estimator</a></td><td>Monthly token cost of a workload, and what model routing saves</td></tr>
    <tr><td><b>Inference estimator</b></td><td><a href="#ai-budget">AI budget &amp; TCO</a></td><td>Monthly inference spend from users, requests and tokens</td></tr>
    <tr><td><b>Three-year plan</b></td><td><a href="#ai-budget">AI budget &amp; TCO</a></td><td>Build, run and change costs over three years</td></tr>
    <tr><td><b>Use-case ROI calculator</b></td><td><a href="#usecase-roi">Use-case ROI &amp; portfolio</a></td><td>Net value, ROI, payback and risk-adjusted value of one use case</td></tr>
    <tr><td><b>Use-case portfolio</b></td><td><a href="#usecase-roi">Use-case ROI &amp; portfolio</a></td><td>Ranks use cases by value, feasibility and risk</td></tr>
    <tr><td><b>Is the agent worth it?</b></td><td><a href="#agent-spectrum">Automation vs digital workers vs agents</a></td><td>Agent versus automation versus people, on cost and value</td></tr>
    <tr><td><b>Your estimate (automation)</b></td><td><a href="#automation-ideas">15 AI automation ideas</a></td><td>Hours and money an automation saves each year</td></tr>
    <tr><td><b>AI value scorecard</b></td><td><a href="#ai-value">AI value &amp; KPIs</a></td><td>A KPI scorecard for an AI programme</td></tr>
    <tr><td><b>AI risk heatmap</b></td><td><a href="#ai-board">Board &amp; risk reporting</a></td><td>Likelihood and impact of AI risks, for board reporting</td></tr>
    <tr><td><b>CX value calculator</b></td><td><a href="#cx-metrics">CX metrics &amp; value calculator</a></td><td>Containment, handle time, agent FTEs and savings for a contact center</td></tr>
    <tr><td><b>Review-load calculator</b></td><td><a href="#agent-governance">Agents watching agents</a></td><td>How many people it takes to review agent actions, with and without reviewer agents</td></tr>
    <tr><td><b>RICE / ICE calculator</b></td><td><a href="#pm-map">AI PM learning map</a></td><td>Prioritizes features by reach, impact, confidence and effort</td></tr>
    <tr><td><b>Context budget builder</b></td><td><a href="#prompt-advanced">Advanced prompting &amp; context</a></td><td>Fits instructions, examples, retrieved text and history into a context window</td></tr>
    <tr><td><b>Source readiness</b></td><td><a href="#data-readiness">Data readiness assessment</a></td><td>Scores each data source on access, quality, ownership and legal use</td></tr>
    <tr><td><b>Plan your test suite</b></td><td><a href="#fde-testing">Conversation regression testing</a></td><td>How many test conversations to run, and how long a run takes</td></tr>
    <tr><td><b>Redesign work, task by task</b></td><td><a href="#ai-operating-model">AI operating model &amp; workforce</a></td><td>Hours AI could free in a role, task by task</td></tr>
    <tr><td><b>Intent treatment scorer</b></td><td><a href="#cx-migration">IVR &amp; legacy bot migration</a></td><td>Which intents to automate, assist or leave with people</td></tr>
    <tr><td><b>Build a QA rubric</b></td><td><a href="#cx-qa">QA at scale &amp; omnichannel</a></td><td>A weighted quality score for conversations</td></tr>
    <tr><td><b>Vendor comparison</b></td><td><a href="#vendors">Vendor comparison</a></td><td>Weighted scores for AI vendors against your criteria</td></tr>
    <tr><td><b>Decision lab</b></td><td><a href="#agent-decisions">Agent goals &amp; decision making</a></td><td>How an agent scores actions against weighted goals</td></tr>
  </table></div>
  <h2>Formula calculators by page</h2>
  <p class="muted">Most concept pages end with a few small calculators next to the formulas they illustrate.</p>
  <div class="card tablewrap"><table>
    <tr><th>Area</th><th>Page</th><th>#</th><th>Calculators</th></tr>
    <tr><td>Start here</td><td><a href="#overview">Big picture</a></td><td>2</td><td>Cost per request · End-to-end latency</td></tr>
    <tr><td>Models &amp; ML</td><td><a href="#llm-types">8 types of LLMs</a></td><td>1</td><td>Mixture of Experts: active parameters</td></tr>
    <tr><td>Models &amp; ML</td><td><a href="#how-llms-work">How LLMs work (deep dive)</a></td><td>3</td><td>Parameter count of a transformer · Training compute · Perplexity</td></tr>
    <tr><td>Models &amp; ML</td><td><a href="#ml-basics">ML fundamentals</a></td><td>1</td><td>Test-set confidence</td></tr>
    <tr><td>Models &amp; ML</td><td><a href="#nn-arch">Neural networks: architectures &amp; learning</a></td><td>5</td><td>Training steps · RoPE rotation frequencies · Convolution output size · Parameters in a conv layer · Attention vs state-space cost</td></tr>
    <tr><td>Models &amp; ML</td><td><a href="#post-training">How models are trained</a></td><td>2</td><td>Bradley–Terry preference model · Preference labeling budget</td></tr>
    <tr><td>Models &amp; ML</td><td><a href="#model-selection">Model selection &amp; strategy</a></td><td>4</td><td>Self-hosting break-even · Compute-optimal training (Chinchilla) · Tier routing cost · Fine-tuning cost</td></tr>
    <tr><td>RAG &amp; knowledge</td><td><a href="#rag">Retrieval-Augmented Generation &amp; its math</a></td><td>1</td><td>Context budget</td></tr>
    <tr><td>RAG &amp; knowledge</td><td><a href="#rag-variants">RAG architectures</a></td><td>3</td><td>Graph RAG global search: LLM calls · Agentic RAG expected cost · Reciprocal rank fusion (Hybrid RAG)</td></tr>
    <tr><td>RAG &amp; knowledge</td><td><a href="#jev">JEV vs LLM</a></td><td>1</td><td>Cost-optimal threshold</td></tr>
    <tr><td>RAG &amp; knowledge</td><td><a href="#vector-search">Vector search &amp; long context</a></td><td>2</td><td>Index memory · Long context vs RAG cost</td></tr>
    <tr><td>RAG &amp; knowledge</td><td><a href="#context-retrieval">Context retrieval across stores</a></td><td>2</td><td>Recall gain from multi-query · RAPTOR tree depth</td></tr>
    <tr><td>Agents</td><td><a href="#agents">AI agents: the loop &amp; its anatomy</a></td><td>6</td><td>Cost of the loop · When to compact · ReAct trajectory · Tree of Thought search size · Compounding reliability · With a retry per step</td></tr>
    <tr><td>Agents</td><td><a href="#patterns">Harness, loop &amp; graph engineering</a></td><td>2</td><td>pass@k · Iterations to reach the quality bar</td></tr>
    <tr><td>Agents</td><td><a href="#tool-call">Agent tools &amp; tool calls</a></td><td>3</td><td>Cache expected latency · Expected attempts with validation · Tool-schema overhead</td></tr>
    <tr><td>Agents</td><td><a href="#workflows">Workflows &amp; patterns</a></td><td>3</td><td>Majority voting (parallelization) · Routing savings · Reflection: diminishing returns</td></tr>
    <tr><td>Agents</td><td><a href="#build-agent">How to build an AI agent</a></td><td>1</td><td>Monthly running cost</td></tr>
    <tr><td>Agents</td><td><a href="#agent-catalog">Agent catalog (30 + 100)</a></td><td>1</td><td>Verification agent effect</td></tr>
    <tr><td>Agents</td><td><a href="#agent-runtime">Agents in production</a></td><td>3</td><td>Long task without checkpoints · Expected retries with checkpoints · RPA vs agent cost</td></tr>
    <tr><td>Agents</td><td><a href="#agent-decisions">Agent goals &amp; decision making</a></td><td>5</td><td>Goal-weighted score · Goal progress · Expected utility · Bayes update · ε-greedy expected reward</td></tr>
    <tr><td>Agents</td><td><a href="#agent-swarms">Multi-agent systems: swarms &amp; orchestrators</a></td><td>4</td><td>Hybrid router cost · Routing accuracy end to end · Majority vote of k agents · Swarm cost multiplier</td></tr>
    <tr><td>Protocols</td><td><a href="#mcp">Model Context Protocol &amp; server roles</a></td><td>3</td><td>Why a standard: M × N → M + N · Gateway rate limit (token bucket) · Availability of a multi-server call</td></tr>
    <tr><td>Protocols</td><td><a href="#mcp-protocol">MCP protocol &amp; clients</a></td><td>2</td><td>List calls saved by caching · Latency with an input-required round trip</td></tr>
    <tr><td>Protocols</td><td><a href="#agent-payments">Agent payments &amp; commerce</a></td><td>2</td><td>Maximum exposure under a mandate · Micropayment overhead</td></tr>
    <tr><td>Prompting &amp; AI at work</td><td><a href="#ai-roles">AI roles &amp; systems design</a></td><td>1</td><td>Break-even point for a system</td></tr>
    <tr><td>Prompting &amp; AI at work</td><td><a href="#sop-workflow">SOP → AI workflow</a></td><td>1</td><td>Errors that reach review</td></tr>
    <tr><td>Prompting &amp; AI at work</td><td><a href="#automation-ideas">15 AI automation ideas</a></td><td>2</td><td>Net value of an automation · Time saved per year</td></tr>
    <tr><td>Prompting &amp; AI at work</td><td><a href="#prompt-skills">Prompt vs Project vs Skill</a></td><td>1</td><td>Repeat prompt vs skill</td></tr>
    <tr><td>Prompting &amp; AI at work</td><td><a href="#prompt-eng">Prompt engineering guide</a></td><td>1</td><td>Prompt cost</td></tr>
    <tr><td>Prompting &amp; AI at work</td><td><a href="#prompt-advanced">Advanced prompting &amp; context</a></td><td>2</td><td>Self-consistency accuracy · Few-shot overhead</td></tr>
    <tr><td>Architecture</td><td><a href="#optimization">LLM optimization &amp; serving</a></td><td>4</td><td>Does it fit in GPU memory? · Decode speed bound · Prompt caching savings · Speculative decoding speedup</td></tr>
    <tr><td>Architecture</td><td><a href="#reference-arch">Reference architecture &amp; the AI OS</a></td><td>1</td><td>Availability: series vs redundant</td></tr>
    <tr><td>Trust &amp; compliance</td><td><a href="#guardrails">AI guardrails</a></td><td>1</td><td>Defense in depth</td></tr>
    <tr><td>Trust &amp; compliance</td><td><a href="#ai-security">AI security (OWASP)</a></td><td>2</td><td>Risk score · Residual risk after layered controls</td></tr>
    <tr><td>Trust &amp; compliance</td><td><a href="#ai-compliance">Responsible AI, regulation &amp; compliance</a></td><td>4</td><td>Disparate impact ratio · Equal opportunity difference · Maximum administrative fine · Bias-audit impact ratio (NYC LL 144)</td></tr>
    <tr><td>Build &amp; ship</td><td><a href="#agent-kit">Agent dev kit &amp; project structure</a></td><td>1</td><td>Always-on context cost</td></tr>
    <tr><td>Build &amp; ship</td><td><a href="#llmops">ADLC &amp; LLMOps</a></td><td>4</td><td>Eval pass-rate confidence interval · A/B test sample size · Population stability index (drift) · Golden set size</td></tr>
    <tr><td>Build &amp; ship</td><td><a href="#llm-judge">LLM as a judge</a></td><td>4</td><td>Agreement rate · Cohen&#x27;s kappa · Failure recall · Position consistency</td></tr>
    <tr><td>Build &amp; ship</td><td><a href="#automation-pipelines">Automation pipelines</a></td><td>3</td><td>Exponential backoff · Success with retries · Pipeline reliability</td></tr>
    <tr><td>Applied AI</td><td><a href="#voice">Voice agent layers</a></td><td>2</td><td>Latency budget · Concurrent calls (Little&#x27;s law)</td></tr>
    <tr><td>Applied AI</td><td><a href="#applied-ml">Recommenders, forecasting, vision &amp; robotics</a></td><td>2</td><td>Weighted absolute percentage error · Intersection over union</td></tr>
    <tr><td>Applied AI</td><td><a href="#doc-ai">Document AI &amp; NLP</a></td><td>2</td><td>F1 score · Straight-through processing</td></tr>
    <tr><td>Customer service AI</td><td><a href="#cx-metrics">CX metrics &amp; value calculator</a></td><td>5</td><td>Resolved containment · Average handle time · First-contact resolution · Agent FTE from workload · Self-service cost difference</td></tr>
    <tr><td>FDE kit</td><td><a href="#fde-testing">Conversation regression testing</a></td><td>1</td><td>Simulated conversations per run</td></tr>
    <tr><td>CAIO · Chief AI Officer</td><td><a href="#caio">CAIO playbook</a></td><td>2</td><td>Value realization rate · AI spend intensity</td></tr>
    <tr><td>CAIO · Chief AI Officer</td><td><a href="#ai-strategy">AI strategy builder</a></td><td>2</td><td>Value from adoption · Value at stake</td></tr>
    <tr><td>CAIO · Chief AI Officer</td><td><a href="#usecase-roi">Use-case ROI &amp; portfolio</a></td><td>3</td><td>Simple ROI · Risk-adjusted 3-year net value · Payback period</td></tr>
    <tr><td>CAIO · Chief AI Officer</td><td><a href="#ai-budget">AI budget &amp; TCO</a></td><td>2</td><td>Monthly inference cost · Cost per FTE-equivalent</td></tr>
    <tr><td>CAIO · Chief AI Officer</td><td><a href="#ai-value">AI value &amp; KPIs</a></td><td>2</td><td>KPI progress · Difference-in-differences</td></tr>
    <tr><td>CAIO · Chief AI Officer</td><td><a href="#ai-board">Board &amp; risk reporting</a></td><td>1</td><td>Risk score</td></tr>
    <tr><td>CAIO · Chief AI Officer</td><td><a href="#ai-operating-model">AI operating model &amp; workforce</a></td><td>1</td><td>Hours AI could free in a role</td></tr>
  </table></div>
  <div class="callout">Prices, rates and throughput in the calculators are examples or placeholders. Replace them with your own figures before you use a result in a decision. Playgrounds and simulators (the agent loop, gradient descent, topologies and others) are not counted here.</div>
</section>'''

after_section('glossary', PAGE)
nav_after('glossary', 'calculators', 'amber', 'All calculators')
rep("const CHANGES=[", "const CHANGES=[{v:'27',d:'2026-12-01',t:'All calculators',items:['New page listing all 142 calculators: 23 calculator tools and 119 formula calculators, with links to their pages']},")

SRC.write_text(s, encoding='utf-8')
print('applied: calculators index')
