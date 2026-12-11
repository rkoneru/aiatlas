"""
Content update (2026-12-11), from nine infographics the site owner supplied. One ("From prompts
to powerful systems": LLM, RAG, agent, MCP) is already covered by the home page ladder and is not
duplicated. The other eight extend existing pages:

- AI security:            Zero trust for AI systems and agents (+ diagram)
- Reference architecture:  Enterprise AI foundation (+ diagram)
- Use-case ROI:            Five AI architectures and where they pay off
- AI strategy:             AI strategy map: advantage, architecture, execution
- Responsible AI & compliance: AI governance map: regulation, standards, roles, controls
- Automation vs agents:    Types of AI agents; AI agents vs agentic AI (levels 0-5)
- AI roadmaps:             Agentic AI roadmap

Adjusted: dated product and model names (GPT-4, BabyAGI, AutoGPT) are left out or generalized,
since they go stale; each section links to the Atlas pages that go deeper.

    python3 scripts/content/2026-12-infographics.py
"""
import sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'id="zero-trust"' in s:
    sys.exit('already applied')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:90]!r}')
    s = s.replace(old, new)

def before_merged(mid, html):
    rep(f'<div id="{mid}" class="merged">', html.strip('\n') + '\n' + f'<div id="{mid}" class="merged">')

def append_to_section(page_id, html):
    global s
    i = s.index(f'<section id="{page_id}"')
    j = s.index('</section>', i)
    s = s[:j] + html.strip('\n') + '\n' + s[j:]

# ---------------------------------------------------------------- 1. Zero trust (AI security)
append_to_section('ai-security', '''
  <h2 id="zero-trust">Zero trust for AI systems and agents</h2>
  <p>The core principle: <b>network location does not equal trust</b>. Every request, from a remote user, a corporate laptop, a personal phone, an attacker inside the network, or an AI agent, passes the same checks before it reaches applications, databases, cloud services, files or APIs. Trust is earned on every request, not assumed.</p>
  <div data-flow="zerotrust" data-theme="soft"></div>
  <div class="card tablewrap"><table>
    <tr><th>Step</th><th>Question</th><th>Check</th><th>For AI agents</th></tr>
    <tr><td><b>1</b></td><td>Who are you?</td><td>Strong authentication: single sign-on and MFA</td><td>Each agent has its own identity, and acts for a user through delegated, scoped tokens</td></tr>
    <tr><td><b>2</b></td><td>What are you using?</td><td>Device health and compliance</td><td>The agent's runtime: a known, patched, sandboxed environment</td></tr>
    <tr><td><b>3</b></td><td>What's the context?</td><td>Location, time, network and risk signals</td><td>The task, the data's sensitivity, and whether the request came from untrusted content</td></tr>
    <tr><td><b>4</b></td><td>What can you access?</td><td>Least-privilege policy for this request</td><td>Per-tool scopes, amount and rate limits, approval for risky actions</td></tr>
    <tr><td><b>5</b></td><td>Keep verifying</td><td>Continuous monitoring and re-evaluation</td><td>Trace every tool call; revoke access when behaviour drifts</td></tr>
  </table></div>
  <div class="grid g2">
    <div class="card"><span class="tag" style="color:var(--pink)">Traditional perimeter</span><h3>Relies on network boundaries</h3><p>Inside the network means trusted, outside means untrusted; access is based on location and is broad once inside. If the perimeter is breached, everything behind it is exposed, and an agent with network access inherits that trust.</p></div>
    <div class="card"><span class="tag" style="color:var(--green)">Zero trust</span><h3>Relies on verification and least privilege</h3><p>No implicit trust, ever. Every request is verified on identity, device and context, with least privilege always. Risk stays lower even inside the network, which matters when agents act at machine speed.</p></div>
  </div>
  <p class="muted" style="font-size:13px">See <a href="#agent-runtime">agent identity standards</a>, <a href="#guardrails">AI guardrails</a> and <a href="#hitl-controls">Human-in-the-loop controls</a>. Adapted from a "Zero Trust Architecture" infographic; the agent column is this site's.</p>
''')

# ---------------------------------------------------------------- 2. Enterprise AI foundation (Reference architecture)
before_merged('ai-os', '''
  <h2>Enterprise AI foundation</h2>
  <p>From isolated AI solutions to reusable enterprise capabilities: build the shared layers once, and let every app, copilot, assistant and agent use them.</p>
  <div data-flow="aifound" data-theme="soft"></div>
  <div class="card tablewrap"><table>
    <tr><th>Layer</th><th>What it holds</th></tr>
    <tr><td><b>AI experiences</b></td><td>Chat and Q&amp;A, employee productivity, business insights, process automation, domain agents</td></tr>
    <tr><td><b>AI &amp; agent orchestration</b></td><td>Plan and route, manage lifecycle, use tools, execute workflows, human-in-the-loop</td></tr>
    <tr><td><b>Enterprise AI foundation</b></td><td><b>Model &amp; AI services</b> (model access and governance, ML and generative AI, responsible AI) · <b>Enterprise knowledge</b> (content intelligence, search and RAG, relationship intelligence, enterprise context) · <b>Tools &amp; integration</b> (agent tools and APIs, system integration, event-driven and real-time) · <b>Evaluation &amp; observability</b> (quality and safety evaluation, technical and business monitoring, audit and traceability, cost and FinOps)</td></tr>
    <tr><td><b>Interoperability layer</b></td><td>Data, APIs, events, MCP, A2A, standard connectors</td></tr>
    <tr><td><b>Data platforms &amp; enterprise systems</b></td><td>Analytics and AI data platforms, enterprise applications, SaaS, OT, IoT and manufacturing, external partners where relevant</td></tr>
    <tr><td><b>Technical foundations</b> (across all)</td><td>Identity and access, security, architecture standards, AI registry and reuse, observability, cost management</td></tr>
    <tr><td><b>Governance &amp; lifecycle</b> (across all)</td><td>AI governance, risk and compliance, evaluation and testing, audit and evidence, lifecycle management, policies and guardrails</td></tr>
  </table></div>
  <div class="grid g3">
    <div class="card"><h3>Start small</h3><p>Deliver value through real use cases first; let the platform grow from what they need.</p></div>
    <div class="card"><h3>Think enterprise</h3><p>Turn recurring needs into reusable capabilities: the second use case should be cheaper than the first.</p></div>
    <div class="card"><h3>Evolve continuously</h3><p>Adapt as technology, needs and maturity change; keep the layers swappable.</p></div>
  </div>
  <p class="muted" style="font-size:13px">See <a href="#ai-tech-stack">Enterprise AI tech stack</a> for the products behind each layer, and <a href="#ai-system-design">AI system design</a>. Adapted from an "Enterprise AI Foundation" infographic.</p>
''')

# ---------------------------------------------------------------- 3. Five architectures (Use-case ROI)
before_merged('agent-roi', '''
  <h2>Five AI architectures and where they pay off</h2>
  <div class="card tablewrap"><table>
    <tr><th>Architecture</th><th>How it flows</th><th>Use it for</th><th>Why it pays</th><th>Watch out</th></tr>
    <tr><td><b>1 · Decision intelligence</b></td><td>Data → analytics → model → decision engine → action</td><td>Strategy, forecasting, business optimization</td><td>Turns data into decisions that move revenue</td><td>Decisions nobody acts on; measure the action, not the model</td></tr>
    <tr><td><b>2 · Personalization engine</b></td><td>User data → tracking → feature store → model → output</td><td>Marketing, recommendations, user experience</td><td>Tailored experiences raise engagement</td><td>Consent, privacy and filter bubbles. See <a href="#applied-ml">Recommenders</a></td></tr>
    <tr><td><b>3 · Single agent</b></td><td>Goal → memory → reasoning → tools → execution</td><td>Task automation, structured workflows</td><td>Handles multi-step tasks with context and logic</td><td>Use a fixed workflow if the steps never change. See <a href="#agents">AI agents</a></td></tr>
    <tr><td><b>4 · Multi-agent</b></td><td>Goal → planner agent → task agents → shared memory → output</td><td>Complex workflows needing coordination</td><td>Spreads work across specialists for efficiency and scale</td><td>Cost and hand-off errors grow with each agent. See <a href="#agent-swarms">Multi-agent systems</a></td></tr>
    <tr><td><b>5 · Autonomous system</b></td><td>Input → perception → reasoning → planning → execution → feedback</td><td>End-to-end automation of a business process</td><td>Improves from feedback with little manual work</td><td>Highest risk: needs limits, monitoring and human oversight. See <a href="#hitl-controls">Human-in-the-loop controls</a></td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Start at the simplest architecture that does the job; ROI usually falls as autonomy rises faster than value. Adapted from "5 AI architectures that drive real business ROI" (Prem Natarajan); the "Watch out" column is this site's.</p>
''')

# ---------------------------------------------------------------- 4. Strategy map (AI strategy)
before_merged('ai-adoption', '''
  <h2>AI strategy map: advantage → architecture → execution</h2>
  <div class="grid g3">
    <div class="card"><span class="tag" style="color:var(--blue)">Strategy</span><h3>AI advantage map</h3><p><b>Where does AI create competitive advantage?</b> Walk the value chain (discover, design, build, market, deliver) against what matters (speed, cost, quality, scale, risk). Then write the <b>AI advantage thesis</b>: where AI changes the game, where it merely optimizes, and where it does not belong.</p></div>
    <div class="card"><span class="tag" style="color:var(--purple)">Architecture</span><h3>AI operating system</h3><p><b>How do we deliver AI consistently at scale?</b> <b>Control and coherence</b>: strategy and investment guardrails, governance and responsible AI. <b>Shared enablement</b>: data platforms, model and tool stack, security and integration. <b>Distributed value creation</b>: embedded domain teams, product owners, adoption and change. Centralize what must be shared; decentralize where value is created.</p></div>
    <div class="card"><span class="tag" style="color:var(--green)">Execution</span><h3>AI execution engine</h3><p><b>What actually gets built and shipped?</b> A <b>portfolio</b> of value buckets (revenue growth, cost efficiency, product and innovation, decision quality, customer experience, risk and resilience, capability building), <b>strategic programs</b> (intelligent sales, smart operations, autonomous customer service, intelligent risk and compliance, AI-augmented workforce, AI-powered products), and <b>projects</b> (MVPs, integrations, process redesign, model deployment), each with a value metric, a business owner and an adoption owner.</p></div>
  </div>
  <p class="muted" style="font-size:13px">Every project should trace up to a program, a value bucket and the advantage thesis; if it can't, question it. See <a href="#ai-operating-model">AI operating model</a> and <a href="#usecase-roi">Use-case ROI &amp; portfolio</a>. Adapted from an "AI Strategy Map" infographic.</p>
''')

# ---------------------------------------------------------------- 5. Governance map (Compliance)
before_merged('responsible-ai', '''
  <h2>AI governance map</h2>
  <p>The laws, standards, roles and controls behind responsible enterprise AI, on one page.</p>
  <div class="card tablewrap"><table>
    <tr><th>Pillar</th><th>Area</th><th>What it includes</th></tr>
    <tr><td rowspan="3"><b>Regulation</b></td><td>AI-specific laws</td><td>EU AI Act (prohibited practices, high-risk systems, transparency obligations, general-purpose AI models); other jurisdictions: South Korea AI Basic Act, Japan AI Promotion Act, China's generative AI measures, Council of Europe Framework Convention on AI</td></tr>
    <tr><td>Related laws</td><td>Privacy: GDPR, CCPA, India DPDP Act, Brazil LGPD. Sector rules: financial model risk, hiring and employment, medical devices, consumer protection</td></tr>
    <tr><td>Cyber and resilience</td><td>NIS2, DORA (financial services), EU Cyber Resilience Act</td></tr>
    <tr><td rowspan="4"><b>Standards</b></td><td>ISO/IEC</td><td>42001 AI management system · 23894 AI risk management · 42005 AI impact assessment · 22989 concepts and terminology</td></tr>
    <tr><td>NIST</td><td>AI Risk Management Framework 1.0 (govern, map, measure, manage) and its Generative AI Profile</td></tr>
    <tr><td>Principles</td><td>OECD AI Principles, UNESCO Recommendation on the Ethics of AI, G7 Hiroshima Process code of conduct</td></tr>
    <tr><td>AI security</td><td>OWASP Top 10 for LLM Applications, OWASP Top 10 for Agentic Applications, MITRE ATLAS</td></tr>
    <tr><td rowspan="2"><b>Roles</b></td><td>EU AI Act operators</td><td>Provider, deployer, importer, distributor: obligations depend on which you are</td></tr>
    <tr><td>In the organization</td><td>AI governance board, chief AI officer, data protection officer, CISO, model owner, internal audit</td></tr>
    <tr><td rowspan="7"><b>Controls</b></td><td>AI inventory</td><td>Every model, system and agent in use, with owner and purpose</td></tr>
    <tr><td>Risk assessment</td><td>Risk tiering and impact assessment</td></tr>
    <tr><td>Model assurance</td><td>Evaluations, bias testing, red teaming</td></tr>
    <tr><td>Data controls</td><td>Classification, lineage, data loss prevention, retention</td></tr>
    <tr><td>Monitoring and audit</td><td>Logging, audit trail, incident response</td></tr>
    <tr><td>Human oversight</td><td>Approval, escalation, the ability to stop the system. See <a href="#hitl-controls">Human-in-the-loop controls</a></td></tr>
    <tr><td>Agent controls</td><td>Agent identity, least privilege, tool permissions. See <a href="#ai-security">AI security</a></td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Adapted from an "AI Governance Frameworks" map (Prashant Rathi). Laws and dates change: check the <a href="#ai-compliance">global tracker</a> above before relying on any one.</p>
''')

# ---------------------------------------------------------------- 6 & 7. Agent types and agentic AI (Automation vs agents)
before_merged('agent-fit', '''
  <h2>Types of AI agents</h2>
  <div class="card tablewrap"><table>
    <tr><th>Type</th><th>How it works</th><th>Best for</th><th>Don't use when</th><th>Example</th></tr>
    <tr><td><b>Simple reflex</b></td><td>Reacts to the current input with fixed rules; no memory</td><td>Simple, repetitive tasks with clear rules</td><td>The task needs context or planning</td><td>Auto-reply emails</td></tr>
    <tr><td><b>LLM agent</b></td><td>A language model reasons, plans and responds</td><td>General-purpose assistance</td><td>Results must be deterministic or safety-critical</td><td>Research assistant</td></tr>
    <tr><td><b>Tool-using</b></td><td>The model decides when to call tools (APIs, apps, code)</td><td>Tasks that need real data or actions</td><td>Tools are unreliable or unavailable</td><td>Book a flight, update a CRM</td></tr>
    <tr><td><b>Planning</b></td><td>Breaks a goal into steps, then executes the plan</td><td>Multi-step tasks with a clear goal</td><td>One-step tasks</td><td>Plan a full trip itinerary</td></tr>
    <tr><td><b>Memory</b></td><td>Keeps short- and long-term memory across sessions</td><td>Personalized, ongoing work</td><td>One-off or stateless tasks; privacy-sensitive data without consent</td><td>Personal assistant</td></tr>
    <tr><td><b>Multi-agent</b></td><td>Several agents with specific roles collaborate</td><td>Complex work needing different skills</td><td>Small or simple tasks</td><td>Researcher, writer and editor team</td></tr>
    <tr><td><b>Hierarchical</b></td><td>A manager agent delegates to sub-agents</td><td>Large goals with clear structure</td><td>Delegation adds nothing</td><td>Company research team</td></tr>
    <tr><td><b>Self-improving</b></td><td>Learns from feedback, results or its environment</td><td>Evolving, long-running tasks</td><td>Behaviour must stay fixed and consistent</td><td>Code agent that learns from its errors</td></tr>
    <tr><td><b>RAG agent</b></td><td>Retrieves knowledge before answering</td><td>Up-to-date or domain-specific answers</td><td>The model's own knowledge is enough</td><td>Market research agent</td></tr>
    <tr><td><b>Code agent</b></td><td>Writes, runs and fixes code</td><td>Software development and automation</td><td>Critical systems without review</td><td>Build a web app from a prompt. See <a href="#agentic-coding">Agentic coding</a></td></tr>
    <tr><td><b>Web browsing</b></td><td>Navigates the web, gathers information, takes actions</td><td>Research, data collection, monitoring</td><td>Sensitive or privacy-critical tasks</td><td>Competitor monitoring</td></tr>
    <tr><td><b>Computer use</b></td><td>Operates a computer's interface: clicks, types, uses apps</td><td>Desktop workflows without an API</td><td>High-risk systems or sensitive data</td><td>Generate reports in a spreadsheet. See <a href="#computer-use">Computer-use agents</a></td></tr>
    <tr><td><b>Autonomous</b></td><td>Sets its own sub-goals and runs long tasks with little supervision</td><td>Long-running, open-ended goals</td><td>Human oversight is required</td><td>End-to-end business research and analysis</td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Real agents combine several types: a production support agent is usually tool-using, RAG and memory at once. Adapted from a "Types of AI agents" cheatsheet (Anastasiia Shapovalova); product names left out because they change quickly.</p>
  <h2>AI agents vs agentic AI</h2>
  <div class="grid g2">
    <div class="card"><span class="tag" style="color:var(--blue)">AI agent</span><h3>Does one specific task when asked</h3><p>"Summarize this PDF" → done. Acts only when told. Examples: email writer, document summarizer, simple chatbot. Measure it on being <b>fast, cheap and accurate</b>.</p></div>
    <div class="card"><span class="tag" style="color:var(--purple)">Agentic AI system</span><h3>Plans, executes and improves tasks</h3><p>Chooses its next steps from goals, often with several agents, memory and tools. Examples: research assistant, data analyst, autonomous code reviewer. Measure it on handling complexity, learning, and <b>needing less supervision</b>.</p></div>
  </div>
  <div class="card tablewrap"><table>
    <tr><th>Level</th><th>What it does</th></tr>
    <tr><td><b>0</b></td><td>Runs a command</td></tr>
    <tr><td><b>1</b></td><td>Assists step by step</td></tr>
    <tr><td><b>2</b></td><td>Completes small tasks on its own</td></tr>
    <tr><td><b>3</b></td><td>Several agents collaborate</td></tr>
    <tr><td><b>4</b></td><td>Corrects itself using memory</td></tr>
    <tr><td><b>5</b></td><td>Fully independent and self-improving</td></tr>
  </table></div>
  <div class="grid g2">
    <div class="card"><h3>How they work inside</h3><ul style="margin:0;padding-left:18px"><li><b>ReAct</b>: think → act → check → repeat</li><li><b>Plan and execute</b>: a planner, then an executor</li><li><b>Hierarchical</b>: a manager assigns tasks</li><li><b>Crew chat</b>: roles collaborate in conversation</li><li><b>Author–critic</b>: create, then review</li><li><b>Reflection loop</b>: self-check and fix</li></ul><p style="margin:8px 0 0">See <a href="#agents">AI agents</a> and <a href="#workflows">Workflows &amp; patterns</a>.</p></div>
    <div class="card"><h3>Which one to use</h3><ul style="margin:0;padding-left:18px"><li><b>Quick, one-off task</b> → a simple agent</li><li><b>Multi-step task</b> → a planner and an executor</li><li><b>Ongoing or creative work</b> → an agentic system</li></ul><p style="margin:8px 0 0"><b>To build one:</b> a single agent needs one clear task, a tool, defined input and output, helpers (database, search) and tests. An agentic system adds a goal, a framework, roles, communication, memory, rules and limits, connected tools and <b>human checks</b>.</p></div>
  </div>
  <p class="muted" style="font-size:13px">Adapted from an "AI agents vs agentic AI" infographic. Most production value today sits at levels 1 to 3; levels 4 and 5 need the controls on <a href="#hitl-controls">Human-in-the-loop controls</a>.</p>
''')

# ---------------------------------------------------------------- 8. Agentic AI roadmap (Roadmaps)
before_merged('careers', '''
  <h2>Agentic AI roadmap</h2>
  <p>Eleven stages from programming to secure, monitored agents. <b>Must do</b> items are the core; the rest are optional or tools to try.</p>
  <div class="card tablewrap"><table>
    <tr><th>Stage</th><th>Must do</th><th>Optional</th><th>Tools &amp; tech</th></tr>
    <tr><td><b>1 · Programming &amp; prompting</b></td><td>Python, prompt engineering, context management, multi-agent and role prompts, task planning</td><td>JavaScript, TypeScript, shell, file handling, goal-oriented prompting, self-critique and retry</td><td>APIs, web scraping. See <a href="#prog-fundamentals">Programming fundamentals</a></td></tr>
    <tr><td><b>2 · Basics of AI agents</b></td><td>What agents are; autonomous vs semi-autonomous; architectures; goal decomposition; task planning; decision policies</td><td>Action planning</td><td>MCP, A2A. See <a href="#agents">AI agents</a></td></tr>
    <tr><td><b>3 · LLMs &amp; APIs</b></td><td>Function calling, tool invocation and output parsing, prompt chaining</td><td>API authentication, rate limiting</td><td>Claude, OpenAI, Gemini, Llama, Mistral APIs. See <a href="#model-selection">Model selection</a></td></tr>
    <tr><td><b>4 · Tool use &amp; integration</b></td><td>A tool-use system; external API calls</td><td>File read and write, code execution, memory, search and retrieval, calculator</td><td>See <a href="#tool-call">Agent tools</a></td></tr>
    <tr><td><b>5 · Agent frameworks</b></td><td></td><td>Pick one and learn it well</td><td>LangGraph, LangChain, AutoGen, CrewAI, LlamaIndex, Semantic Kernel, Haystack, the Claude Agent SDK</td></tr>
    <tr><td><b>6 · Orchestration &amp; automation</b></td><td></td><td>Event triggers, guardrails and validation</td><td>LangGraph, n8n, Make, Zapier. See <a href="#automation-pipelines">Automation pipelines</a></td></tr>
    <tr><td><b>7 · Memory management</b></td><td>Short-term and long-term memory</td><td>Vector stores</td><td>Chroma, FAISS, Pinecone, Weaviate, pgvector</td></tr>
    <tr><td><b>8 · Knowledge &amp; RAG</b></td><td>RAG, embedding models, data loaders, document indexing, query refinement</td><td></td><td>See <a href="#rag">RAG</a></td></tr>
    <tr><td><b>9 · Deployment</b></td><td></td><td>API deployment, serverless functions, vector database hosting, agent hosting</td><td>FastAPI, Docker, Kubernetes, Streamlit, Gradio. See <a href="#ai-hosting">AI hosting</a></td></tr>
    <tr><td><b>10 · Monitoring &amp; evaluation</b></td><td>Agent evaluation metrics, human feedback, logging and tracing</td><td>Custom dashboards</td><td>OpenTelemetry, LangSmith, Grafana, Prometheus. See <a href="#agent-evals">Agent evaluation</a></td></tr>
    <tr><td><b>11 · Security &amp; governance</b></td><td>Prompt-injection protection, API key management, user authentication, output filtering, red-team testing</td><td></td><td>See <a href="#ai-security">AI security</a></td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Adapted from an "Agentic AI Roadmap 2026" infographic; model names generalized, the Claude Agent SDK and pgvector added, and Atlas links added.</p>
''')

# ---------------------------------------------------------------- diagrams
DEFS = r"""
DEFS.zerotrust={vb:[1000,330],title:'Zero trust: never trust, always verify',nodes:[Q('usr',10,20,'User','remote','blue','A person working from anywhere.',150,58),
 Q('dev',10,95,'Managed device','corporate','blue','A company laptop.',150,58),
 Q('byo',10,170,'Unmanaged device','BYOD','amber','A personal phone or tablet.',150,58),
 Q('agt',10,245,'AI agent','service identity','purple','An agent acting for a user, with its own identity.',150,58),
 Object.assign(Q('zt',330,100,'Enforcement layer','identity · device · context','green','Verify identity (MFA, SSO), assess device health, check context, enforce least privilege, monitor continuously.',190,90),{badge:'check'}),
 Q('den',345,250,'Access denied','fails a check','pink','Any failed check, including attackers inside the network.',160,58),
 Q('app',680,20,'Applications','','gray','',150,52),Q('db',680,90,'Databases','','gray','',150,52),Q('cl',680,160,'Cloud services','','gray','',150,52),Q('api',680,230,'APIs & tools','','gray','Including the tools and MCP servers agents call.',150,52)],
 edges:[E('usr','zt'),E('dev','zt'),E('byo','zt'),E('agt','zt'),E('zt','den',{dash:1}),E('zt','app'),E('zt','db'),E('zt','cl'),E('zt','api')],
 steps:[{title:'Any requester',n:['usr','dev','byo','agt'],t:'People, devices and agents, wherever they are.'},{title:'Verify',e:['usr>zt','dev>zt','byo>zt','agt>zt'],t:'Identity, device health and context, on every request.'},{title:'Least privilege',e:['zt>app','zt>db','zt>cl','zt>api'],t:'Only what this request needs.'},{title:'Deny',e:['zt>den'],t:'Fail a check, no access, whatever the network.'}]};
DEFS.aifound={vb:[1000,380],title:'Enterprise AI foundation',nodes:[Q('exp',200,10,'AI experiences','apps · copilots · agents','blue','Chat and Q&A, employee productivity, business insights, process automation, domain agents.',600,58),
 Q('orc',200,88,'AI & agent orchestration','plan · tools · workflows · human-in-the-loop','purple','Plan and route, manage lifecycle, use tools, execute workflows, human-in-the-loop.',600,58),
 Q('mod',200,166,'Models & AI services','access · governance','green','Model access and governance, ML and generative AI, responsible AI.',140,62),
 Q('kn',353,166,'Enterprise knowledge','search · RAG · context','teal','Content intelligence, search and RAG, relationship intelligence, enterprise context.',140,62),
 Q('tl',506,166,'Tools & integration','APIs · events','amber','Agent tools and APIs, system integration, event-driven and real-time.',140,62),
 Q('ev',660,166,'Evaluation & observability','quality · audit · FinOps','pink','Quality and safety evaluation, monitoring, audit and traceability, cost and FinOps.',140,62),
 Q('io',200,250,'Interoperability','data · APIs · events · MCP · A2A','blue','Data, APIs, events, MCP, A2A and standard connectors.',600,52),
 Q('dp',200,320,'Data platforms & enterprise systems','analytics · apps · SaaS · OT/IoT','gray','Data platforms, enterprise applications, SaaS, OT and IoT, external partners.',600,52),
 Q('tf',10,120,'Technical foundations','identity · security · registry','orange','Identity and access, security, architecture standards, AI registry and reuse, observability, cost management.',160,120),
 Q('gv',830,120,'Governance & lifecycle','risk · evals · audit · policy','purple','AI governance, risk and compliance, evaluation and testing, audit and evidence, lifecycle, policies and guardrails.',160,120)],
 edges:[E('exp','orc'),E('orc','kn'),E('kn','io'),E('io','dp'),E('tf','mod',{dash:1}),E('gv','ev',{dash:1})],
 steps:[{title:'Experiences',n:['exp'],t:'What people use: apps, copilots, assistants and agents.'},{title:'Orchestration',e:['exp>orc'],t:'Plan, route, use tools and keep humans in the loop.'},{title:'Shared foundation',n:['mod','kn','tl','ev'],e:['orc>kn'],t:'Models, knowledge, tools and evaluation, built once and reused.'},{title:'Interoperability',e:['kn>io'],t:'MCP, A2A, APIs, events and connectors.'},{title:'Data and systems',e:['io>dp'],t:'The platforms and systems AI reads and acts on.'},{title:'Foundations and governance',e:['tf>mod','gv>ev'],t:'Identity, security and cost on one side; risk, evaluation and audit on the other, across every layer.'}]};
""".strip('\n') + '\n'
rep('DEFS.idp={', DEFS + 'DEFS.idp={')

# glossary + changelog
NEW_TERMS = r"""['Zero trust','sec',1,'A security model where no request is trusted for its network location: identity, device and context are verified on every request, with least privilege.','d','ai-security'],
['Agentic AI','agent',1,'Systems that plan, execute and improve multi-step work toward a goal, often with several agents, memory and tools; broader than a single task agent.','d','agent-spectrum'],
"""
i = s.index('const AC=[')
j = s.index('\n];', i)
s = s[:j] + '\n' + NEW_TERMS.rstrip('\n').rstrip(',') + ',' + s[j:]
rep("const CHANGES=[", "const CHANGES=[{v:'33',d:'2026-12-11',t:'Zero trust, enterprise AI foundation, governance map and agent types',items:['AI security: zero trust for AI systems and agents','Reference architecture: the enterprise AI foundation','Use-case ROI: five AI architectures and where they pay off','AI strategy: the advantage → architecture → execution map','Responsible AI & compliance: the AI governance map (regulation, standards, roles, controls)','Automation vs agents: 13 types of AI agents, and AI agents vs agentic AI','AI roadmaps: the agentic AI roadmap']},")

SRC.write_text(s, encoding='utf-8')
print('applied: 8 sections, 2 diagrams, 2 terms')
