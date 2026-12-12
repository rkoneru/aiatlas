"""
Content update (2026-12-12), from sixteen infographics the site owner supplied.

Already covered, not duplicated: Agentic AI Roadmap 2026 (added to /roadmaps/ on 11 Dec),
Specialized agents in context engineering systems and The router / orchestrator (both on
/agent-swarms/), One architecture diagram that explains every AI agent (the anatomy and SPAR
sections on /agents/).

Added or extended:
- AI roadmaps:            12 frameworks every AI engineer should know
- 8 types of LLMs:        newer architectures (HRM, mHC), other model families, and
                          Transformer vs mixture of experts
- RAG architectures:      how RAG evolved, 2020 to 2025
- Workflows & patterns:   20 agent design patterns at a glance
- Human-in-the-loop:      gate engineering (instruction, approval and code gates)
- Advanced prompting:     context engineering for agents (+ diagram): the four operations,
                          what goes in the window, and good practices (three infographics)
- Harness, loop & graph:  graph engineering, six terms
- AI strategy:            a practical AI implementation checklist
- Agents watching agents: AI governance in eight steps, with metrics and common mistakes

    python3 scripts/content/2026-12-batch16.py
"""
import sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'id="gate-engineering"' in s:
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

# ---------------------------------------------------------------- 12 frameworks (roadmaps)
before_merged('careers', '''
  <h2>12 frameworks every AI engineer should know</h2>
  <div class="card tablewrap"><table>
    <tr><th>Framework</th><th>Category</th><th>What it's for</th><th>Best for</th></tr>
    <tr><td><b>LangGraph</b></td><td>Agents</td><td>Stateful, multi-agent workflows as graphs: cycles, conditional flows, human-in-the-loop</td><td>Agent workflows that need control</td></tr>
    <tr><td><b>CrewAI</b></td><td>Agents</td><td>Role-based agents that collaborate and delegate tasks</td><td>Multi-agent teams</td></tr>
    <tr><td><b>Microsoft Agent Framework</b></td><td>Agents</td><td>Building and orchestrating agents, with enterprise integration and workflow support; the successor to AutoGen and Semantic Kernel</td><td>Enterprise agents on Microsoft's stack</td></tr>
    <tr><td><b>Haystack</b></td><td>RAG</td><td>Modular pipelines for retrieval, search and question answering</td><td>Production RAG and search</td></tr>
    <tr><td><b>LlamaIndex</b></td><td>RAG</td><td>Connects models to your data: connectors, indexes, query engines, agents</td><td>Knowledge-heavy apps</td></tr>
    <tr><td><b>FAISS</b></td><td>Vector search</td><td>A library for fast similarity search over very large vector sets, with GPU support</td><td>Vector search inside your own service</td></tr>
    <tr><td><b>ChromaDB</b></td><td>Vector database</td><td>A lightweight vector database with metadata filtering</td><td>Prototypes and small RAG apps</td></tr>
    <tr><td><b>Pinecone · Qdrant · Weaviate</b></td><td>Vector database</td><td>Scalable vector databases, managed or self-hosted</td><td>Production vector search</td></tr>
    <tr><td><b>vLLM</b></td><td>Serving</td><td>High-throughput LLM inference with efficient memory use</td><td>Serving open models at scale. See <a href="#optimization">LLM serving</a></td></tr>
    <tr><td><b>Ollama</b></td><td>Local models</td><td>Run open models on a laptop or server with one command</td><td>Local development and private experiments</td></tr>
    <tr><td><b>Hugging Face Transformers</b></td><td>Models</td><td>Pretrained models for text, vision and audio, on PyTorch and other back ends</td><td>Using and fine-tuning open models</td></tr>
    <tr><td><b>XGBoost</b></td><td>Classical ML</td><td>Gradient-boosted trees: fast, accurate, handles missing values</td><td>Tabular data. See <a href="#ml-basics">ML fundamentals</a></td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Learn one tool per category well before collecting more. Provider SDKs (for example the Claude Agent SDK) belong next to the agent frameworks. Adapted from a "12 AI frameworks every AI engineer should know" infographic; the Microsoft entry is updated to Microsoft Agent Framework.</p>
''')

# ---------------------------------------------------------------- llm-types additions
append_to_section('llm-types', '''
  <h2>Newer architectures and other model families</h2>
  <div class="grid g2">
    <div class="card"><span class="tag" style="color:var(--purple)">Research</span><h3>HRM · Hierarchical Reasoning Model</h3><p>A small recurrent model (Sapient Intelligence, 2025) with a slow high-level planning module and a fast low-level execution module. It reported strong results on reasoning puzzles with very few parameters and training examples. A research direction, not yet a general-purpose model.</p></div>
    <div class="card"><span class="tag" style="color:var(--blue)">Research</span><h3>mHC · Manifold-constrained hyper-connections</h3><p>An architecture change from DeepSeek researchers: wider residual connections between layers, constrained so training stays stable at scale. It's a building block inside a Transformer rather than a separate model type.</p></div>
  </div>
  <div class="card tablewrap"><table>
    <tr><th>Other families</th><th>What they do</th><th>In an agent</th></tr>
    <tr><td><b>Diffusion models</b></td><td>Generate images, audio or video by gradually removing noise</td><td>Media generation tools. See <a href="#gen-media">Generative media</a></td></tr>
    <tr><td><b>Embedding models</b></td><td>Turn text, images or code into vectors that capture meaning</td><td>Retrieval and memory. See <a href="#vector-search">Vector search</a></td></tr>
    <tr><td><b>Rerankers and retrieval models</b></td><td>Score how relevant each passage is to a query</td><td>Better RAG. See <a href="#rag">RAG</a></td></tr>
    <tr><td><b>Reinforcement-learning policies</b></td><td>Learn actions from rewards</td><td>Control, robotics, and training reasoning models</td></tr>
    <tr><td><b>Hybrid systems</b></td><td>Combine several of the above</td><td>Most production agents: an LLM plus embeddings, a reranker and small specialists</td></tr>
  </table></div>
  <h2>Transformer vs mixture of experts</h2>
  <div class="grid g2">
    <div class="card"><h3>Dense Transformer</h3><p>Each decoder block has masked self-attention and <b>one feed-forward network that every token passes through</b>. Powerful at understanding context, but every parameter works on every token, so cost grows with model size.</p></div>
    <div class="card"><h3>Mixture of experts (MoE)</h3><p>The same block, but the feed-forward network is replaced by several <b>experts</b> and a <b>router</b> that sends each token to only a few of them (for example 2 of 64). Total parameters can be huge while the compute per token stays small. All experts must still fit in memory.</p></div>
  </div>
  <p class="muted" style="font-size:13px">Attention, layer norms and residual connections are the same in both; only the feed-forward part changes. See the MoE calculator on this page and <a href="#nn-arch">Neural networks</a>. Adapted from "8 types of models used in AI agents" and "Transformer vs mixture of experts" (Limestone Digital) infographics.</p>
''')

# ---------------------------------------------------------------- RAG evolution
before_merged('rag-compare', '''
  <h2>How RAG evolved</h2>
  <div class="card tablewrap"><table>
    <tr><th>Stage</th><th>When</th><th>What changed</th><th>Weak spot it fixed</th></tr>
    <tr><td><b>Naive RAG</b></td><td>2020 (Lewis et al.)</td><td>Embed the question, run one vector search, pass the chunks to the model</td><td>Models answering from memory alone. Remaining problem: weak chunks in, weak answer out, with no checks</td></tr>
    <tr><td><b>Advanced RAG</b></td><td>2023 (Gao et al. survey)</td><td>Rewrite the query, search with vectors and keywords (hybrid), rerank to keep the best chunks</td><td>Poor recall and irrelevant chunks</td></tr>
    <tr><td><b>GraphRAG</b></td><td>2024 (Microsoft Research)</td><td>A model turns documents into entities and relationships; community summaries answer big-picture questions</td><td>Questions about a whole corpus that no single chunk answers</td></tr>
    <tr><td><b>Agentic RAG</b></td><td>2025</td><td>An agent decides when and where to search (vector store, graph, web, SQL), checks the results, and repeats if needed</td><td>One-shot retrieval that can't recover from a miss</td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Each stage costs more than the last; most production systems are advanced RAG with an agentic step only where questions need it. Adapted from "The evolution of RAG" infographic.</p>
''')

# ---------------------------------------------------------------- 20 design patterns (workflows)
before_merged('llm-workflows', '''
  <h2>20 agent design patterns at a glance</h2>
  <div class="card tablewrap"><table>
    <tr><th>Group</th><th>Pattern</th><th>In one line</th></tr>
    <tr><td rowspan="5"><b>Workflows</b><br><span class="muted">structure tasks</span></td><td>1 · Prompt chaining</td><td>Fixed steps in a row; a gate between steps catches errors</td></tr>
    <tr><td>2 · Routing</td><td>Classify the input, then send it to a specialist prompt or model</td></tr>
    <tr><td>3 · Parallelization</td><td>Independent subtasks run at the same time, then merge</td></tr>
    <tr><td>4 · Orchestrator–workers</td><td>A lead model splits work it can't plan in advance and delegates it</td></tr>
    <tr><td>5 · Evaluator–optimizer</td><td>Generate, grade against clear criteria, repeat until it passes</td></tr>
    <tr><td rowspan="5"><b>Reasoning</b><br><span class="muted">better decisions</span></td><td>6 · ReAct</td><td>Reason, act with a tool, read the result, repeat</td></tr>
    <tr><td>7 · Plan-and-execute</td><td>A planner writes the steps; an executor runs them; replan if a step fails</td></tr>
    <tr><td>8 · Reflection</td><td>The model critiques and fixes its own draft before answering</td></tr>
    <tr><td>9 · Tree of thoughts</td><td>Explore several reasoning paths as a tree; score, prune, keep the best</td></tr>
    <tr><td>10 · Self-consistency</td><td>Ask several times; keep the most common answer</td></tr>
    <tr><td rowspan="5"><b>Capabilities</b><br><span class="muted">tools, context, controls</span></td><td>11 · Tool use</td><td>The model returns a structured call; your code runs it and returns the result</td></tr>
    <tr><td>12 · Agentic RAG</td><td>Retrieval is a tool the agent can call, refine and repeat</td></tr>
    <tr><td>13 · Memory</td><td>The context window for now; a vector store or database for later</td></tr>
    <tr><td>14 · Human-in-the-loop</td><td>A person approves or edits before irreversible actions</td></tr>
    <tr><td>15 · Guardrails</td><td>Checks on input and output block injection, data leaks and off-policy answers</td></tr>
    <tr><td rowspan="5"><b>Multi-agent</b><br><span class="muted">distribute work</span></td><td>16 · Supervisor</td><td>A central agent assigns work to specialists and collects results</td></tr>
    <tr><td>17 · Hierarchical teams</td><td>Supervisors manage teams, so large workflows stay manageable</td></tr>
    <tr><td>18 · Hand-off</td><td>Control passes to the agent best suited for the next step</td></tr>
    <tr><td>19 · Agent-as-tool</td><td>The main agent calls a sub-agent like a function and stays in charge</td></tr>
    <tr><td>20 · Debate</td><td>Agents critique each other; a judge decides</td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Go deeper: workflows below; reasoning on <a href="#agents">AI agents</a> and <a href="#reasoning-models">Reasoning models</a>; capabilities on <a href="#tool-call">Agent tools</a>, <a href="#rag-variants">RAG architectures</a>, <a href="#hitl-controls">Human-in-the-loop controls</a> and <a href="#guardrails">Guardrails</a>; multi-agent on <a href="#agent-swarms">Multi-agent systems</a>. Adapted from "Top 20 AI agent design patterns" (Limestone Digital).</p>
''')

# ---------------------------------------------------------------- Gate engineering (hitl-controls)
append_to_section('hitl-controls', '''
  <h2 id="gate-engineering">Gate engineering: make AI check its work before it ships</h2>
  <p><b>A prompt asks the AI to behave. A gate checks that it did.</b> You don't need to be an engineer to build gates; what you need depends on what the AI is allowed to touch.</p>
  <div class="card tablewrap"><table>
    <tr><th>Gate</th><th>What it is</th><th>Use it for</th><th>When it makes sense</th><th>Where it lives</th></tr>
    <tr><td><b>1 · Instruction gates</b><br><span class="muted">anyone using AI</span></td><td>Rules in the AI's instructions that it must check before it answers</td><td>Brand voice, fact and source checks before publishing, format rules for reports</td><td>The AI only drafts and you still review; low cost if one slips through</td><td>Project instructions or a skill in your AI assistant</td></tr>
    <tr><td><b>2 · Approval gates</b><br><span class="muted">teams letting AI act</span></td><td>The AI prepares the action; a person approves before anything is sent, paid or published</td><td>Customer replies, refunds above a limit, campaigns before they go live</td><td>The AI acts outside your screen; mistakes cost money or trust</td><td>Approval steps in n8n, Zapier, Power Automate; requests in Slack or Teams</td></tr>
    <tr><td><b>3 · Code gates</b><br><span class="muted">builders and engineering</span></td><td>Automated checks that block the agent until the work passes. No pass, no next step</td><td>Tests before a commit, security scans before a deploy, blocking risky commands</td><td>Agents run unsupervised; production systems; many changes a day</td><td>Hooks in Claude Code, CI checks such as GitHub Actions, review and scanning tools</td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Rule of thumb: if the AI only drafts, a written checklist is enough; if it sends, pays or publishes, add a human approval; if agents run while you sleep, enforce gates in code. Adapted from "What is gate engineering?" (Hamza Khalid).</p>
''')

# ---------------------------------------------------------------- Context engineering (prompt-advanced)
append_to_section('prompt-advanced', '''
  <h2>Context engineering for agents</h2>
  <p>An agent is only as good as what's in its context window when it decides. Context engineering is the work of putting the right information there, and nothing else, on every step.</p>
  <div data-flow="ctxops" data-theme="soft"></div>
  <div class="card tablewrap"><table>
    <tr><th>Operation</th><th>What it means</th><th>How</th></tr>
    <tr><td><b>Write</b></td><td>Save context outside the window for later</td><td>Long-term memory (across sessions), short-term memory (within a session), a runtime state object</td></tr>
    <tr><td><b>Read</b></td><td>Pull in only what this step needs</td><td>From tools, memory and knowledge, selected by relevance</td></tr>
    <tr><td><b>Compress</b></td><td>Keep the meaning, drop the tokens</td><td>Summarize long history; trim old tool results; keep decisions and open tasks</td></tr>
    <tr><td><b>Isolate</b></td><td>Split context so each part stays focused</td><td>Separate state, sandboxed environments, sub-agents with their own windows</td></tr>
  </table></div>
  <div class="grid g2">
    <div class="card"><h3>What goes in the window</h3><ol style="margin:0;padding-left:20px"><li><b>System prompt</b>: role, behaviour and rules</li><li><b>User message</b>, with <b>query augmentation</b>: rewrite or enrich it</li><li><b>Retrieved documents</b> from external sources</li><li><b>Tool definitions</b> and results</li><li><b>Memory</b>: a memory file and the message history</li></ol></div>
    <div class="card"><h3>Good practices</h3><ul style="margin:0;padding-left:18px"><li><b>Compression</b>: replace long history with a summary plus recent messages</li><li><b>Truncation</b>: drop the oldest or least relevant messages first, never the instructions</li><li><b>Structuring</b>: put context in labelled sections or structured fields, not one blob</li><li><b>Continuity</b>: carry key facts and decisions across sessions</li><li><b>Prioritization</b>: instructions and the current task first, background last; cut from the bottom</li></ul></div>
  </div>
  <p class="muted" style="font-size:13px">With Claude: prompt caching keeps the stable top of the window cheap, compaction summarizes long runs, context editing clears old tool results, and skills load instructions only when they're needed. See <a href="#context-retrieval">Context retrieval</a>. Adapted from three context-engineering infographics (Limestone Digital and others).</p>
''')

# ---------------------------------------------------------------- Graph engineering (patterns)
before_merged('harness', '''
  <h2>Graph engineering: six terms</h2>
  <div class="card tablewrap"><table>
    <tr><th>Term</th><th>What it means</th></tr>
    <tr><td><b>Node</b></td><td>One step in the graph. It can hold a single tool call, an agent, or a whole loop that works something out before handing off the result</td></tr>
    <tr><td><b>Edge / route</b></td><td>The paths between nodes. A node can have several outgoing routes</td></tr>
    <tr><td><b>Conditional edge</b></td><td>A dynamic route: code or a model looks at the current state and decides which node runs next. This is where quality gates and safety checks are enforced</td></tr>
    <tr><td><b>State machine</b></td><td>The shape of the graph: every node is a state the work can be in, with a check at each one deciding where it goes next. A flow in n8n is one</td></tr>
    <tr><td><b>Shared state</b></td><td>The data every node reads and writes, for example messages, context and the next step. One object travels the whole graph</td></tr>
    <tr><td><b>Agent loop</b></td><td>A node that acts, observes the result and repeats until done, without a person prompting each step</td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">The state machine is the shape; shared state is what actually moves through it. LangGraph, n8n and most workflow engines use these ideas. Adapted from a "Graph engineering" infographic.</p>
''')

# ---------------------------------------------------------------- Implementation checklist (ai-strategy)
before_merged('ai-adoption', '''
  <h2>A practical AI implementation checklist</h2>
  <div class="card tablewrap"><table>
    <tr><th>Step</th><th>Do this</th><th>Why</th></tr>
    <tr><td><b>1 · Start with time, not technology</b></td><td>Find low-judgement, repetitive, rules-based, data-heavy work</td><td>Eliminate low-value work rather than buying technology</td></tr>
    <tr><td><b>2 · Be honest about your data</b></td><td>Know where it lives, whether it's structured or scattered, and whether you can trust it. If not, fix that first</td><td>AI amplifies your data, good or bad. See <a href="#data-readiness">Data readiness</a></td></tr>
    <tr><td><b>3 · Pick one function, not the whole business</b></td><td>One function, one problem, one outcome; marketing, sales, customer service and aftermarket are strong starts</td><td>Start small, build momentum, show success</td></tr>
    <tr><td><b>4 · Use AI to surface insight, not make decisions</b></td><td>Highlight patterns and anomalies, flag risks early, speed up analysis; people make the final call</td><td>AI informs judgement; humans own the decision</td></tr>
    <tr><td><b>5 · Embed it into existing tools</b></td><td>Use the tools teams already use; make AI invisible when it works</td><td>Adoption happens in the flow of work, not in new platforms</td></tr>
    <tr><td><b>6 · Upskill before you outsource</b></td><td>Name internal owners and champions; build prompt and AI skills in the team</td><td>Capability compounds; dependency doesn't</td></tr>
    <tr><td><b>7 · Measure time saved and decisions improved</b></td><td>Track hours saved, insight quality, response speed and outcomes. If behaviour doesn't change, it isn't delivering value</td><td>Measure impact, not activity. See <a href="#ai-value">AI value &amp; KPIs</a></td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Sustainable AI adoption = people + process + data + practice. Start simple, learn fast, improve continuously. Adapted from "A practical AI implementation checklist" (Paul Bensley).</p>
''')

# ---------------------------------------------------------------- Governance in 8 steps (agent-governance)
append_to_section('agent-governance', '''
  <h2>AI governance in eight steps</h2>
  <div class="card tablewrap"><table>
    <tr><th>Step</th><th>What to do</th></tr>
    <tr><td><b>1 · Define AI use cases</b></td><td>Identify every AI application, map its business impact, classify it by risk (low to critical)</td></tr>
    <tr><td><b>2 · Establish policies and standards</b></td><td>Acceptable use, data handling rules, model usage guidelines, compliance requirements</td></tr>
    <tr><td><b>3 · Assign ownership</b></td><td>Model owners, accountability, governance roles, escalation paths</td></tr>
    <tr><td><b>4 · Build guardrails</b></td><td>Input and output validation, prompt-injection protection, tool access control, rate limits. See <a href="#guardrails">AI guardrails</a></td></tr>
    <tr><td><b>5 · Implement monitoring</b></td><td>Track usage and decisions, log outputs, detect anomalies, measure performance</td></tr>
    <tr><td><b>6 · Enable human oversight</b></td><td>Human-in-the-loop for high-risk tasks, approval workflows, review checkpoints. See <a href="#hitl-controls">Human-in-the-loop controls</a></td></tr>
    <tr><td><b>7 · Ensure compliance and audit</b></td><td>Audit trails, alignment with regulation (GDPR, the EU AI Act), explainability reports. See <a href="#ai-compliance">Compliance</a></td></tr>
    <tr><td><b>8 · Optimize and improve</b></td><td>Analyze failures, update policies, refine systems, keep a feedback loop</td></tr>
  </table></div>
  <div class="grid g3">
    <div class="card"><h3>Common mistakes</h3><ul style="margin:0;padding-left:18px"><li>No risk classification → tag risk early</li><li>No ownership → assign clear accountability</li><li>Static policies → update them continuously</li><li>No logs → enable full traceability</li></ul></div>
    <div class="card"><h3>Key metrics</h3><ul style="margin:0;padding-left:18px"><li>Policy violation rate</li><li>Model accuracy and drift</li><li>Audit coverage (%)</li><li>Cost per AI workflow</li><li>Human intervention rate</li></ul></div>
    <div class="card"><h3>Best practices</h3><ul style="margin:0;padding-left:18px"><li>Start governance before scaling</li><li>Combine technical and policy controls</li><li>Prioritize high-risk use cases</li><li>Build audit-first systems</li><li>Align with business KPIs</li></ul></div>
  </div>
  <p class="muted" style="font-size:13px">Typical stack: a policy engine (for example Open Policy Agent), tracing and monitoring tools, logs, identity and access management, and audit dashboards. Adapted from "AI governance framework for enterprises" (Manas Dasgupta).</p>
''')

# ---------------------------------------------------------------- diagram
DEFS = r"""
DEFS.ctxops={vb:[1000,330],title:'Context engineering: write, read, compress, isolate',nodes:[Object.assign(Q('win',380,125,'Context window','what the model sees now','purple','System prompt, the user message, retrieved documents, tools and memory: only what this step needs.',220,80),{badge:'check'}),
 Q('wr',40,20,'Write','memory · state','blue','Save facts, progress and decisions outside the window: long-term memory, short-term memory, a state object.',180,62),
 Q('rd',40,240,'Read','tools · memory · knowledge','teal','Pull in only the relevant pieces for this step.',180,62),
 Q('cp',760,20,'Compress','summarize · trim','amber','Summarize long history and trim old tool results to keep the meaning with fewer tokens.',180,62),
 Q('is',760,240,'Isolate','sub-agents · sandbox','green','Give sub-agents and sandboxes their own context so each stays focused.',180,62)],
 edges:[E('win','wr',{dash:1,l:'save'}),E('rd','win',{l:'select'}),E('win','cp',{l:'shrink'}),E('win','is',{dash:1,l:'split'})],
 steps:[{title:'The window',n:['win'],t:'Everything the model can use on this step.'},{title:'Write',e:['win>wr'],t:'Save what matters outside the window.'},{title:'Read',e:['rd>win'],t:'Bring back only what this step needs.'},{title:'Compress',e:['win>cp'],t:'Keep the meaning, drop the tokens.'},{title:'Isolate',e:['win>is'],t:'Separate contexts for sub-agents and tools.'}]};
""".strip('\n') + '\n'
rep('DEFS.idp={', DEFS + 'DEFS.idp={')

# glossary + changelog
NEW_TERMS = r"""['Gate engineering','agent',1,'Adding checks an AI\'s work must pass before it ships: instruction gates, human approval gates and automated code gates.','d','hitl-controls'],
['Conditional edge','agent',2,'In an agent graph, a route chosen at run time by code or a model from the current state; where quality and safety checks usually sit.','d','patterns'],
['Shared state','agent',2,'In an agent graph, the single data object (messages, context, next step) that every node reads and updates.','d','patterns'],
"""
i = s.index('const AC=[')
j = s.index('\n];', i)
s = s[:j] + '\n' + NEW_TERMS.rstrip('\n').rstrip(',') + ',' + s[j:]
rep("const CHANGES=[", "const CHANGES=[{v:'34',d:'2026-12-12',t:'Patterns, context engineering, gates and governance steps',items:['Workflows & patterns: 20 agent design patterns at a glance','Advanced prompting: context engineering for agents (write, read, compress, isolate)','Human-in-the-loop controls: gate engineering','Harness, loop & graph engineering: six graph terms','8 types of LLMs: HRM, mHC, other model families, Transformer vs mixture of experts','RAG architectures: how RAG evolved','AI roadmaps: 12 frameworks to know','AI strategy: a practical implementation checklist','Agents watching agents: AI governance in eight steps']},")

SRC.write_text(s, encoding='utf-8')
print('applied: 9 sections, 1 diagram, 3 terms')
