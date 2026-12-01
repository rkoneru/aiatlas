"""
Content update v26 (2026-11-30): architecture diagrams for the Architecture pages.

- AI hosting: one reference architecture each for AWS, Azure, Google Cloud and on-premises
  (the same enterprise assistant: sign-in, front door, app, gateway, agent runtime, models,
  guardrails, retrieval, ingestion, observability, keys and private networking).
- Enterprise AI tech stack: a hybrid cloud and on-premises architecture.
- Data readiness: the pipeline from source systems to AI-ready data.

Applies exact, counted edits to source/atlas.html. Refuses to run twice.

    python3 scripts/content/2026-11-arch-diagrams.py
"""
import json, sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'data-flow="ref-aws"' in s:
    sys.exit('already applied')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:90]!r}')
    s = s.replace(old, new)

def js(x):
    return json.dumps(x, ensure_ascii=False).replace("'", "\\'")[1:-1]

def Q(id, x, y, t, sub, c, d, w=150, h=66, badge=None):
    q = f"Q('{id}',{x},{y},'{js(t)}','{js(sub)}','{c}','{js(d)}',{w},{h})"
    return f"Object.assign({q},{{badge:'{badge}'}})" if badge else q

# ---------------------------------------------------------------- cloud reference architectures
# One layout for all four, so they can be compared box for box.
ROLES = [  # id, x, y, w, h, colour, role
    ('u',   10, 140, 140, 66, 'gray',   'Employees and customers reach the assistant on the web, in chat tools or through an API.'),
    ('fd', 165, 140, 150, 66, 'blue',   'The public entry point: TLS, a web application firewall and DDoS protection.'),
    ('ap', 330, 140, 150, 66, 'teal',   'The application: user interface, session handling and business logic, in containers.'),
    ('gw', 495, 140, 150, 66, 'purple', 'Every model call goes through the gateway: authentication, per-team quotas and token budgets, logging, retries and fallback.'),
    ('ag', 660, 140, 150, 66, 'green',  'Runs the agent loop: plans, calls tools and retrieval, keeps session state and memory.'),
    ('md', 830, 140, 160, 66, 'orange', 'The model service that generates answers, reached privately and with workload identity.'),
    ('idp',165,  20, 150, 58, 'gray',   'Single sign-on for users and workload identities for services: no shared API keys.'),
    ('obs',400,  20, 160, 58, 'amber',  'Logs, metrics and traces for every request, with tokens, cost and latency per team.'),
    ('sec',620,  20, 170, 58, 'pink',   'Customer-managed keys, secrets, and private endpoints so traffic never crosses the public internet.'),
    ('gr', 830,  20, 160, 58, 'pink',   'Screens prompts and responses: prompt injection, harmful content and personal data.'),
    ('src',165, 262, 150, 62, 'gray',   'Where the source documents and records live.'),
    ('ing',400, 262, 160, 62, 'blue',   'Keeps the index fresh: pulls new and changed documents, splits them into chunks and embeds them.'),
    ('vec',660, 262, 150, 62, 'purple', 'The vector (or hybrid) index the agent searches, filtered by what each user may see.'),
]
EDGES = "E('u','fd'),E('fd','ap'),E('ap','gw'),E('gw','ag'),E('ag','md'),E('idp','fd',{dash:1,l:'sign-in'}),E('gw','obs',{dash:1,l:'traces'}),E('sec','ag',{dash:1}),E('gr','md',{dash:1,l:'screen'}),E('src','ing'),E('ing','vec'),E('ag','vec',{bi:1,l:'retrieve'})"
STEPS = "[{title:'Sign in',n:['u'],e:['idp>fd'],t:'Single sign-on; the app acts with the user\\'s identity.'},{title:'Front door',e:['u>fd','fd>ap'],t:'TLS, firewall and DDoS protection in front of the app.'},{title:'Through the gateway',e:['ap>gw','gw>obs'],t:'Quotas, budgets, logging and fallback for every model call.'},{title:'Agent runtime',e:['gw>ag','sec>ag'],t:'Private endpoints and managed keys; no secrets in code.'},{title:'Retrieve',e:['ag>vec'],t:'Search the index, filtered by the user\\'s permissions.'},{title:'Generate safely',e:['ag>md','gr>md'],t:'The model answers; guardrails screen what goes in and comes out.'},{title:'Keep it fresh',e:['src>ing','ing>vec'],t:'New and changed documents are re-indexed automatically.'}]"

CLOUDS = {
  'aws': ('AWS reference architecture', 'An enterprise assistant on AWS', {
    'u': ('Users', 'web · chat · API'), 'fd': ('CloudFront + WAF', 'edge · protection'), 'ap': ('App on ECS / EKS', 'containers'),
    'gw': ('API Gateway', 'auth · throttling'), 'ag': ('Bedrock AgentCore', 'runtime · tools'), 'md': ('Amazon Bedrock', 'models'),
    'idp': ('IAM Identity Center', 'SSO · roles'), 'obs': ('CloudWatch + X-Ray', 'logs · traces'), 'sec': ('KMS + PrivateLink', 'keys · private'),
    'gr': ('Bedrock Guardrails', 'content · PII'), 'src': ('Amazon S3', 'documents'), 'ing': ('Knowledge Bases', 'chunk · embed'), 'vec': ('OpenSearch Serverless', 'vector index')},
    'Amazon Bedrock serves the models, with cross-region inference profiles for capacity. Bedrock AgentCore runs the agent; Knowledge Bases keeps an OpenSearch Serverless index in step with documents in S3. IAM roles and PrivateLink keep calls private and keyless.'),
  'azure': ('Azure reference architecture', 'An enterprise assistant on Azure', {
    'u': ('Users', 'web · Teams · API'), 'fd': ('Front Door + WAF', 'edge · protection'), 'ap': ('App Service / AKS', 'containers'),
    'gw': ('API Management', 'AI gateway · tokens'), 'ag': ('Foundry Agent Service', 'agents · tools'), 'md': ('Microsoft Foundry', 'Azure OpenAI · models'),
    'idp': ('Microsoft Entra ID', 'SSO · identities'), 'obs': ('Azure Monitor', 'App Insights'), 'sec': ('Key Vault + Private Link', 'keys · private'),
    'gr': ('AI Content Safety', 'Prompt Shields'), 'src': ('Blob · SharePoint', 'documents'), 'ing': ('AI Search indexer', 'chunk · vectorize'), 'vec': ('Azure AI Search', 'hybrid index')},
    'Microsoft Foundry serves Azure OpenAI and other models, with Global, Data Zone or Regional deployments. API Management acts as the AI gateway with token limits per team. Entra ID managed identities replace API keys; Private Link keeps traffic on the Microsoft network.'),
  'gcp': ('Google Cloud reference architecture', 'An enterprise assistant on Google Cloud', {
    'u': ('Users', 'web · chat · API'), 'fd': ('Load Balancer + Armor', 'edge · protection'), 'ap': ('Cloud Run / GKE', 'containers'),
    'gw': ('Apigee', 'AI gateway · quotas'), 'ag': ('Vertex AI Agent Engine', 'runtime · sessions'), 'md': ('Vertex AI', 'Gemini · Model Garden'),
    'idp': ('Cloud Identity + IAM', 'SSO · service accounts'), 'obs': ('Cloud Monitoring', 'logs · Cloud Trace'), 'sec': ('Cloud KMS + VPC-SC', 'keys · perimeter'),
    'gr': ('Model Armor', 'prompt screening'), 'src': ('Cloud Storage', 'documents · BigQuery'), 'ing': ('Vertex AI RAG Engine', 'chunk · embed'), 'vec': ('Vector Search', 'vector index')},
    'Vertex AI serves Gemini and partner models; Agent Engine runs the agent with managed sessions and memory. Apigee is the AI gateway. VPC Service Controls draw a perimeter around the data and model services, and Private Service Connect keeps traffic private.'),
  'onprem': ('On-premises reference architecture', 'An enterprise assistant on-premises', {
    'u': ('Users', 'intranet · chat'), 'fd': ('Ingress + WAF', 'reverse proxy'), 'ap': ('App on Kubernetes', 'OpenShift or K8s'),
    'gw': ('LiteLLM', 'keys · budgets · routing'), 'ag': ('LangGraph service', 'tools · state'), 'md': ('vLLM on GPUs', 'open-weight models'),
    'idp': ('Keycloak / AD', 'SSO · OIDC'), 'obs': ('OpenTelemetry', 'Grafana · Langfuse'), 'sec': ('Vault + policies', 'secrets · segmentation'),
    'gr': ('Llama Guard', 'safety · Presidio PII'), 'src': ('File shares · S3', 'Ceph · MinIO'), 'ing': ('Ingestion jobs', 'Docling · embeddings'), 'vec': ('pgvector / Milvus', 'vector index')},
    'Open-weight models served by vLLM on your own GPUs, with an open-source gateway, agent framework, vector store and tracing. Everything can run air-gapped; you own patching, capacity and model updates.'),
}

DEFS = []
SECTIONS = []
for key, (h2, title, svc, blurb) in CLOUDS.items():
    nodes = []
    for (nid, x, y, w, h, c, role) in ROLES:
        t, sub = svc[nid]
        nodes.append(Q(nid, x, y, t, sub, c, role, w, h, badge='check' if nid == 'gr' else None))
    DEFS.append(f"DEFS['ref-{key}']={{vb:[1000,340],title:'{js(title)}',nodes:[{','.join(nodes)}],\n edges:[{EDGES}],\n steps:{STEPS}}};")
    SECTIONS.append(f'''  <h2>{h2}</h2>
  <p>{blurb}</p>
  <div data-flow="ref-{key}" data-theme="soft"></div>''')

rep('''  <p class="muted" style="font-size:13px">Service and instance names change often; check each provider's catalogue for your region. Model availability differs by region and by deployment type.</p>
''', '''  <p class="muted" style="font-size:13px">Service and instance names change often; check each provider's catalogue for your region. Model availability differs by region and by deployment type.</p>
  <p>The four reference architectures below show the same enterprise assistant (single sign-on, a front door, an app, an AI gateway, an agent runtime, models with guardrails, and retrieval over your documents) built from each platform's own services, box for box, so you can compare them directly.</p>
''' + '\n'.join(SECTIONS) + '''
  <p class="muted" style="font-size:13px">Simplified: production adds a second region, CI/CD, budgets and alerts, and evaluation. The service names are one sensible choice per platform, not the only one; the <a href="#ai-tech-stack">tech stack</a> lists alternatives.</p>
''')

# ---------------------------------------------------------------- hybrid architecture (tech stack)
HYB = [
    Q('u', 10, 135, 'Users & apps', 'one entry point', 'gray', 'Apps and agents in the cloud or on-premises call models the same way.', 140, 66),
    Q('gw', 165, 135, 'AI gateway', 'policy routing', 'purple', 'Routes each request by data classification, cost and capacity: restricted data stays on-premises, the rest may use the cloud.', 160, 66, badge='check'),
    Q('lnk', 360, 20, 'Private connectivity', 'Direct Connect · ExpressRoute · Interconnect', 'blue', 'A private link to the cloud (AWS Direct Connect, Azure ExpressRoute or Google Cloud Interconnect), not the public internet.', 190, 62),
    Q('cld', 600, 20, 'Cloud model APIs', 'general data', 'orange', 'Frontier models through Bedrock, Foundry or Vertex AI for data allowed to leave the building.', 160, 62),
    Q('cg', 600, 135, 'Cloud GPUs', 'burst · training', 'amber', 'Rented GPUs for fine-tuning, batch jobs and peaks beyond on-premises capacity.', 160, 66),
    Q('onp', 360, 250, 'On-prem models', 'restricted data', 'green', 'Open-weight models on your own GPUs for restricted or regulated data.', 190, 66),
    Q('dat', 600, 250, 'On-prem data', 'stays in place', 'gray', 'Systems of record and sensitive documents never leave the data center.', 160, 66),
    Q('cp', 820, 135, 'One control plane', 'identity · logs · cost', 'teal', 'One identity provider, one tracing standard, one cost report across cloud and on-premises.', 150, 66),
]
DEFS.append("DEFS.hybrid={vb:[1000,340],title:'Hybrid AI architecture: cloud and on-premises',nodes:[" + ','.join(HYB) + "],\n edges:[E('u','gw'),E('gw','lnk',{l:'general'}),E('lnk','cld'),E('lnk','cg'),E('gw','onp',{l:'restricted'}),E('onp','dat',{bi:1}),E('cld','cp',{dash:1}),E('cg','cp',{dash:1}),E('dat','cp',{dash:1})],\n steps:[{title:'One entry point',n:['u'],e:['u>gw'],t:'Every app calls the same gateway.'},{title:'Classify and route',n:['gw'],t:'Data classification decides where a request may run.'},{title:'General data to the cloud',e:['gw>lnk','lnk>cld'],t:'Over a private link, to frontier models.'},{title:'Burst and train',e:['lnk>cg'],t:'Rent GPUs for peaks and fine-tuning.'},{title:'Restricted data stays',e:['gw>onp','onp>dat'],t:'Open-weight models next to the data.'},{title:'One control plane',e:['cld>cp','cg>cp','dat>cp'],t:'Same identity, tracing and cost reporting everywhere.'}]};")
rep('''  <h2>Choosing</h2>
  <div class="card tablewrap"><table>
    <tr><th>If this matters most</th>''', '''  <h2>Hybrid architecture</h2>
  <p>Most large enterprises run both: cloud models for general work, and models next to the data for what must not leave. The gateway decides per request, from the data's classification, so apps don't have to.</p>
  <div data-flow="hybrid" data-theme="soft"></div>
  <h2>Choosing</h2>
  <div class="card tablewrap"><table>
    <tr><th>If this matters most</th>''')

# ---------------------------------------------------------------- data readiness pipeline
DP = [
    Q('src', 10, 135, 'Sources', 'apps · files · APIs', 'gray', 'Systems of record, document stores, tickets, chat logs and third-party APIs.', 140, 66),
    Q('ing', 175, 135, 'Ingest', 'connectors · CDC', 'blue', 'Connectors and change-data capture bring data in on a schedule or as it changes.', 150, 66),
    Q('qa', 350, 135, 'Quality checks', 'complete · current', 'amber', 'Automated checks for missing fields, duplicates, stale records and broken formats. Failures are reported to the owner.', 150, 66, badge='check'),
    Q('gov', 350, 255, 'Govern', 'owner · access · legal', 'pink', 'Every dataset has an owner, an access policy and a recorded legal basis for this use.', 150, 62),
    Q('prep', 525, 135, 'Prepare', 'clean · chunk · label', 'purple', 'Clean, de-identify where needed, split documents into chunks and label examples.', 150, 66),
    Q('vec', 705, 20, 'Search index', 'vectors · keywords', 'blue', 'Chunks with embeddings and access labels, for retrieval.', 150, 62),
    Q('ft', 705, 135, 'Tables & features', 'for tools and ML', 'teal', "Clean tables the agent's tools query, and features for predictive models.", 150, 66),
    Q('ev', 705, 255, 'Test sets', 'real examples', 'green', 'Real questions and cases with known answers, to evaluate before launch and after every change.', 150, 62),
    Q('ai', 880, 135, 'AI use case', 'RAG · agents · ML', 'orange', 'The use case consumes the index, the tables and the test sets.', 110, 66),
]
DEFS.append("DEFS.dataready={vb:[1000,330],title:'From source systems to AI-ready data',nodes:[" + ','.join(DP) + "],\n edges:[E('src','ing'),E('ing','qa'),E('qa','prep'),E('gov','qa',{dash:1,l:'policy'}),E('prep','vec'),E('prep','ft'),E('prep','ev'),E('vec','ai'),E('ft','ai'),E('ev','ai',{dash:1,l:'evaluate'})],\n steps:[{title:'Sources',n:['src'],t:'List every source the use case needs.'},{title:'Ingest',e:['src>ing'],t:'Connectors and change capture, not one-off exports.'},{title:'Check quality',e:['ing>qa'],t:'Automated checks, reported to the owner.'},{title:'Govern',e:['gov>qa'],t:'Owner, access policy and legal basis for every dataset.'},{title:'Prepare',e:['qa>prep'],t:'Clean, de-identify, chunk and label.'},{title:'Three outputs',e:['prep>vec','prep>ft','prep>ev'],t:'A search index, clean tables and test sets.'},{title:'Feed the use case',e:['vec>ai','ft>ai','ev>ai'],t:'Test sets are as much a data deliverable as the index.'}]};")
rep('''  <h2>What each kind of AI needs from your data</h2>''', '''  <h2>From source to AI-ready data</h2>
  <p>The assessment above tells you whether each source is ready. This is the pipeline that keeps it ready: data flows in continuously, is checked and governed, and comes out as a search index, clean tables and test sets.</p>
  <div data-flow="dataready" data-theme="soft"></div>
  <h2>What each kind of AI needs from your data</h2>''')

rep('DEFS.idp={', '\n'.join(DEFS) + '\nDEFS.idp={')

rep("const CHANGES=[", "const CHANGES=[{v:'26',d:'2026-11-30',t:'Architecture diagrams',items:['AI hosting: reference architectures for AWS, Azure, Google Cloud and on-premises, the same enterprise assistant box for box','Enterprise AI tech stack: a hybrid cloud and on-premises architecture','Data readiness: the pipeline from source systems to AI-ready data']},")

SRC.write_text(s, encoding='utf-8')
print('applied: 6 diagrams')
