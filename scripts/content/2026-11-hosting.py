"""
Content update v25 (2026-11-30): AI hosting on-prem and on AWS, Azure and GCP, an enterprise AI
tech stack, and hyperscaler provisioning calculators for enterprise accounts.

Facts checked against provider documentation on 30 Nov 2026:
- Amazon Bedrock Provisioned Throughput: model units (MUs), no-commitment, 1-month and 6-month
  terms, hourly billing, MU quota requested through AWS Support first.
- Azure (Microsoft Foundry) provisioned throughput: PTUs; Global and Data Zone deployments start
  at 15 PTUs in steps of 5, regional deployments start higher; throughput per PTU varies by model.
- Vertex AI Provisioned Throughput: generative AI scale units (GSUs); throughput per GSU varies by
  model (for example about 2,690 tokens/s for gemini-2.5-flash); excess requests return 429.
Prices and per-unit throughput change often and depend on model, region and contract, so the
calculators use editable assumptions and say so.

Applies exact, counted edits to source/atlas.html. Refuses to run twice.

    python3 scripts/content/2026-11-hosting.py
"""
import re, sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'id="hyperscaler-calc"' in s:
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

def append_to_section(page_id, html):
    global s
    i = s.index(f'<section id="{page_id}"')
    j = s.index('</section>', i)
    s = s[:j] + html.strip('\n') + '\n' + s[j:]

def nav_after(page_id, new_id, color, label):
    global s
    m = re.search(r'<li><a href="#' + re.escape(page_id) + r'"[^\n]*?</a></li>', s)
    if not m:
        sys.exit('nav item not found: ' + page_id)
    li = f'<li><a href="#{new_id}" style="--c:var(--{color})" title="{label}"><i></i>{label}</a></li>'
    line_start = s.rfind('\n', 0, m.start()) + 1
    indent = s[line_start:m.start()]
    s = s[:m.end()] + '\n' + indent + li + s[m.end():]

# ---------------------------------------------------------------- pages
PAGES = []

PAGES.append(('optimization', 'ai-hosting', 'blue', 'AI hosting: on-prem, AWS, Azure &amp; GCP', '''
<section id="ai-hosting" hidden style="--accent:var(--blue)">
  <span class="kicker">Architecture · Hosting</span>
  <h1>AI hosting: on-prem, AWS, Azure &amp; GCP</h1>
  <p class="lead">Where your models run decides your cost, your latency, who sees your data and how fast you can scale. Most enterprises end up with a mix: a provider API for most work, <b>provisioned capacity</b> for steady high-volume traffic, and <b>self-hosted</b> models where data or cost demands it. Walk one request from an app to the capacity that serves it.</p>
  <div data-flow="hosting" data-theme="soft"></div>
  <h2>Four ways to host a model</h2>
  <div class="card tablewrap"><table>
    <tr><th>Model</th><th>What you get</th><th>You pay for</th><th>You run</th><th>Best when</th></tr>
    <tr><td><b>Pay-as-you-go API</b></td><td>A provider's models through Bedrock, Microsoft Foundry or Vertex AI, on shared capacity</td><td>Tokens used</td><td>Nothing but your app</td><td>Starting out, spiky or low volume, newest models</td></tr>
    <tr><td><b>Provisioned throughput</b></td><td>Reserved capacity for one model: PTUs (Azure), model units (Bedrock), GSUs (Vertex AI)</td><td>Units per hour, whether used or not; cheaper with a term</td><td>Capacity planning</td><td>Steady, high-volume, latency-sensitive production traffic</td></tr>
    <tr><td><b>Self-hosted in the cloud</b></td><td>Open-weight or fine-tuned models on cloud GPUs or TPUs, on Kubernetes or a managed endpoint</td><td>GPU hours; much cheaper with commitments</td><td>Serving stack, scaling, patching</td><td>Custom or open models, data control, very high steady volume</td></tr>
    <tr><td><b>On-premises</b></td><td>Your own GPU servers in your data center or a colocation facility</td><td>Hardware up front, power, space, people</td><td>Everything</td><td>Strict sovereignty or air gaps, very high and steady use, existing data-center capacity</td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Size each option with the <a href="#hyperscaler-calc">hyperscaler provisioning calculators</a>. For the strategic view of compute, power and sovereignty, see <a href="#ai-infrastructure">AI infrastructure &amp; sovereignty</a>.</p>
  <h2>The four platforms</h2>
  <div class="grid g2">
    <div class="card"><span class="tag" style="color:var(--orange)">AWS</span><h3>Amazon Web Services</h3><p><b>Models:</b> Amazon Bedrock (Anthropic, Amazon Nova, Meta, Mistral and others), with cross-region inference profiles that spread load across regions in one geography. <b>Custom models:</b> SageMaker AI endpoints, or Bedrock Custom Model Import. <b>Agents:</b> Bedrock AgentCore. <b>Compute:</b> P5 and P6 GPU instances (H100 to B300, and GB300 UltraServers), plus AWS Trainium and Inferentia chips. <b>Enterprise fit:</b> the broadest service catalogue, mature multi-account controls.</p></div>
    <div class="card"><span class="tag" style="color:var(--blue)">Azure</span><h3>Microsoft Azure</h3><p><b>Models:</b> Microsoft Foundry (formerly Azure AI Foundry), including Azure OpenAI and many other model families. Deployments are Global, Data Zone (for example, processed within the US or the EU) or Regional. <b>Custom models:</b> managed compute in Foundry and Azure Machine Learning endpoints. <b>Agents:</b> Foundry Agent Service. <b>Compute:</b> ND H100 and H200 v5, ND GB200 and GB300 v6, and AMD MI300X VMs. <b>Enterprise fit:</b> Microsoft Entra ID, Microsoft 365 and Purview integration.</p></div>
    <div class="card"><span class="tag" style="color:var(--green)">GCP</span><h3>Google Cloud</h3><p><b>Models:</b> Vertex AI with Gemini, plus Anthropic, open models and others in Model Garden. <b>Custom models:</b> Vertex AI endpoints or GKE. <b>Agents:</b> Vertex AI Agent Engine. <b>Compute:</b> A3, A4 and A4X GPU machines (H100 to GB300), and Cloud TPUs including Ironwood. <b>Enterprise fit:</b> BigQuery-centred data platforms, TPUs for cost-efficient serving at scale.</p></div>
    <div class="card"><span class="tag" style="color:var(--gray)">On-prem</span><h3>Your own data center</h3><p><b>Models:</b> open-weight models (Llama, Mistral, Qwen, gpt-oss, Gemma and others). <b>Serving:</b> vLLM, SGLang, NVIDIA NIM or Triton on Kubernetes or OpenShift, with the NVIDIA GPU Operator. <b>Compute:</b> NVIDIA HGX or DGX B200 and B300 systems, AMD MI300X and MI355X. <b>Enterprise fit:</b> full control and air-gapped options; you own capacity planning, power, cooling and refresh cycles.</p></div>
  </div>
  <p class="muted" style="font-size:13px">Service and instance names change often; check each provider's catalogue for your region. Model availability differs by region and by deployment type.</p>
  <h2>Best practices</h2>
  <div class="grid g2">
    <div class="card"><span class="tag">Foundation</span><h3>Start from a landing zone</h3><p>Deploy AI workloads into the same governed foundation as everything else: separate accounts, subscriptions or projects for development, test and production, central logging, policies that block public endpoints, and budgets on every account. Don't let AI become shadow infrastructure.</p></div>
    <div class="card"><span class="tag" style="color:var(--purple)">Network</span><h3>Keep traffic private</h3><p>Reach model endpoints through AWS PrivateLink, Azure Private Link or Google Private Service Connect, and restrict data exfiltration (for example with VPC Service Controls on Google Cloud). Turn off public network access on AI resources in production.</p></div>
    <div class="card"><span class="tag" style="color:var(--pink)">Identity</span><h3>No shared keys</h3><p>Call models with workload identities (IAM roles, managed identities, service accounts), not API keys. Give each app and each agent its own identity and the narrowest permissions, so you can see and limit who spends what.</p></div>
    <div class="card"><span class="tag" style="color:var(--blue)">Gateway</span><h3>One AI gateway in front</h3><p>Route every model call through a gateway (Azure API Management, Apigee, an API gateway on AWS, or LiteLLM on-prem) for authentication, per-team quotas and budgets, logging, retries, fallback and switching models without changing apps.</p></div>
    <div class="card"><span class="tag" style="color:var(--amber)">Capacity</span><h3>Plan quota early</h3><p>Default quotas are low and GPU and provisioned capacity can take weeks to approve. Forecast tokens per minute per model and region, request quota before launch, and agree a capacity plan with your account team for big events.</p></div>
    <div class="card"><span class="tag" style="color:var(--green)">Cost</span><h3>Provision the base, burst the peaks</h3><p>Buy provisioned capacity for your steady baseline and let peaks overflow to pay-as-you-go (Azure calls this spillover). Re-check utilization monthly: provisioned capacity below about two-thirds use is usually money left on the table.</p></div>
    <div class="card"><span class="tag" style="color:var(--teal)">Resilience</span><h3>Plan for the outage</h3><p>Have a second region and a fallback model tested against your evals, with prompts that work on both. Use cross-region routing where residency allows. A 429 from a full quota is an outage to your users.</p></div>
    <div class="card"><span class="tag" style="color:var(--orange)">Data</span><h3>Know where data goes</h3><p>Check each provider's terms on prompt retention, abuse monitoring and training (enterprise APIs generally don't train on your data). Pick deployment types that keep processing in the right geography, and keep the evidence for your data-protection reviews.</p></div>
    <div class="card"><span class="tag" style="color:var(--purple)">FinOps</span><h3>Tag and show back</h3><p>Tag every AI resource with team, product and environment. Report cost per feature and per thousand requests, not just the monthly bill, and alert on daily spend anomalies; a looping agent can burn a month's budget overnight.</p></div>
    <div class="card"><span class="tag" style="color:var(--gray)">Self-hosting</span><h3>Keep GPUs busy</h3><p>Use a serving engine with continuous batching and prefix caching, quantize where quality allows, scale development endpoints to zero, and pack small models onto shared GPUs. Idle GPUs are the most expensive line on the bill.</p></div>
  </div>
  <h2>Enterprise account setup</h2>
  <div class="card tablewrap"><table>
    <tr><th>Area</th><th>AWS</th><th>Azure</th><th>Google Cloud</th><th>On-prem</th></tr>
    <tr><td><b>Organization</b></td><td>AWS Organizations, Control Tower, service control policies</td><td>Management groups, Azure landing zones, Azure Policy</td><td>Organization, folders and projects, organization policies</td><td>Clusters and namespaces per team, admission policies</td></tr>
    <tr><td><b>Identity</b></td><td>IAM Identity Center, IAM roles</td><td>Microsoft Entra ID, managed identities</td><td>Cloud Identity, IAM, Workload Identity Federation</td><td>Active Directory or Keycloak, SPIFFE workload identity</td></tr>
    <tr><td><b>Quota &amp; capacity</b></td><td>Service Quotas; Bedrock model units through AWS Support; EC2 Capacity Blocks for GPUs</td><td>Quota per subscription, region and model; PTU reservations</td><td>Quotas per project and region; Provisioned Throughput orders; GPU and TPU reservations</td><td>Purchase orders and lead times for hardware and power</td></tr>
    <tr><td><b>Commitments</b></td><td>Private pricing agreements; Savings Plans and Reserved Instances; 1- and 6-month model-unit terms</td><td>Microsoft Azure Consumption Commitment (MACC); PTU reservations; reserved VMs</td><td>Committed spend agreements; committed use discounts; provisioned throughput terms</td><td>Hardware financing or leasing, support contracts</td></tr>
    <tr><td><b>Marketplace</b></td><td>AWS Marketplace purchases can count towards a commitment</td><td>Eligible Azure Marketplace purchases count towards MACC</td><td>Google Cloud Marketplace purchases can count towards a commitment</td><td>n/a</td></tr>
    <tr><td><b>Cost tools</b></td><td>Cost Explorer, Budgets, Cost Anomaly Detection</td><td>Cost Management, budgets and alerts</td><td>Cloud Billing reports, budgets, FinOps hub</td><td>OpenCost or Kubecost, power metering</td></tr>
    <tr><td><b>Framework</b></td><td>Well-Architected Generative AI Lens</td><td>Well-Architected Framework for AI workloads</td><td>Well-Architected Framework, AI and ML perspective</td><td>Your own standards, informed by all three</td></tr>
  </table></div>
  <div class="callout">Multi-cloud for AI is usually about models, not servers: one gateway, two providers for your most important workloads, and the freedom to move. Running the same serving stack on every cloud adds cost and skills without much benefit. Check what counts towards your cloud commitment before choosing where to buy a model.</div>
</section>'''))

PAGES.append(('ai-hosting', 'ai-tech-stack', 'purple', 'Enterprise AI tech stack', '''
<section id="ai-tech-stack" hidden style="--accent:var(--purple)">
  <span class="kicker">Architecture · Tech stack</span>
  <h1>Enterprise AI tech stack</h1>
  <p class="lead">The building blocks of an enterprise AI platform, layer by layer, with the equivalent service on <b>AWS</b>, <b>Azure</b>, <b>Google Cloud</b> and an <b>on-premises</b> open-source stack. Use it to compare clouds, to plan a hybrid estate, or to check nothing is missing. Walk the stack from foundations to apps.</p>
  <div data-flow="aistack" data-theme="soft"></div>
  <h2>Layer by layer</h2>
  <div class="card tablewrap"><table>
    <tr><th>Layer</th><th>AWS</th><th>Azure</th><th>Google Cloud</th><th>On-prem / open source</th></tr>
    <tr><td><b>Foundation models</b></td><td>Amazon Bedrock</td><td>Microsoft Foundry (incl. Azure OpenAI)</td><td>Vertex AI (Gemini, Model Garden)</td><td>Open-weight models: Llama, Mistral, Qwen, gpt-oss, Gemma</td></tr>
    <tr><td><b>Custom model serving</b></td><td>SageMaker AI endpoints; Bedrock Custom Model Import</td><td>Foundry managed compute; Azure ML online endpoints</td><td>Vertex AI endpoints</td><td>vLLM, SGLang, NVIDIA NIM, Triton</td></tr>
    <tr><td><b>Containers &amp; GPUs</b></td><td>EKS; EC2 P5/P6; Trainium, Inferentia</td><td>AKS; ND-series VMs</td><td>GKE; A3/A4/A4X; Cloud TPU</td><td>Kubernetes or OpenShift, NVIDIA GPU Operator, Run:ai</td></tr>
    <tr><td><b>Agent runtime</b></td><td>Bedrock AgentCore</td><td>Foundry Agent Service</td><td>Vertex AI Agent Engine</td><td>LangGraph, CrewAI or similar on Kubernetes</td></tr>
    <tr><td><b>Managed RAG</b></td><td>Bedrock Knowledge Bases</td><td>Azure AI Search</td><td>Vertex AI Search; Vertex AI RAG Engine</td><td>LlamaIndex, Haystack</td></tr>
    <tr><td><b>Vector store</b></td><td>OpenSearch Service, Aurora PostgreSQL (pgvector), S3 Vectors</td><td>Azure AI Search, Cosmos DB, PostgreSQL (pgvector)</td><td>Vertex AI Vector Search, AlloyDB, BigQuery vector search</td><td>pgvector, Milvus, Qdrant, OpenSearch</td></tr>
    <tr><td><b>Data platform</b></td><td>S3, Glue, Lake Formation, Redshift</td><td>Microsoft Fabric, Data Lake Storage, Azure Databricks</td><td>BigQuery, Cloud Storage, Dataplex</td><td>Object storage (Ceph, MinIO), Spark, Iceberg</td></tr>
    <tr><td><b>Document processing</b></td><td>Amazon Textract</td><td>Azure AI Document Intelligence</td><td>Document AI</td><td>Docling, Unstructured, Tesseract</td></tr>
    <tr><td><b>AI gateway</b></td><td>API Gateway, or a gateway on EKS</td><td>Azure API Management (AI gateway)</td><td>Apigee</td><td>LiteLLM, Kong, Envoy AI Gateway</td></tr>
    <tr><td><b>Guardrails</b></td><td>Bedrock Guardrails</td><td>Azure AI Content Safety, Prompt Shields</td><td>Model Armor</td><td>Llama Guard, NeMo Guardrails, Presidio</td></tr>
    <tr><td><b>Identity</b></td><td>IAM, IAM Identity Center</td><td>Microsoft Entra ID, managed identities</td><td>Cloud IAM, Workload Identity Federation</td><td>Keycloak, Active Directory, SPIFFE</td></tr>
    <tr><td><b>Secrets &amp; keys</b></td><td>Secrets Manager, KMS</td><td>Key Vault</td><td>Secret Manager, Cloud KMS</td><td>HashiCorp Vault or OpenBao, HSMs</td></tr>
    <tr><td><b>Private network</b></td><td>VPC, PrivateLink</td><td>Virtual networks, Private Link</td><td>VPC, Private Service Connect, VPC Service Controls</td><td>Segmented networks, air gap</td></tr>
    <tr><td><b>Observability</b></td><td>CloudWatch, X-Ray</td><td>Azure Monitor, Application Insights, Foundry tracing</td><td>Cloud Monitoring, Cloud Trace</td><td>OpenTelemetry, Prometheus, Grafana, Langfuse</td></tr>
    <tr><td><b>Evaluation</b></td><td>Bedrock Evaluations</td><td>Foundry evaluations</td><td>Vertex AI Gen AI evaluation service</td><td>promptfoo, Ragas, DeepEval</td></tr>
    <tr><td><b>MLOps</b></td><td>SageMaker Pipelines, Model Registry</td><td>Azure ML pipelines and registries</td><td>Vertex AI Pipelines, Model Registry</td><td>Kubeflow, MLflow, Argo</td></tr>
    <tr><td><b>Governance &amp; catalog</b></td><td>SageMaker Catalog, Lake Formation</td><td>Microsoft Purview</td><td>Dataplex Universal Catalog</td><td>OpenMetadata, DataHub</td></tr>
    <tr><td><b>Cost</b></td><td>Cost Explorer, Budgets</td><td>Cost Management</td><td>Cloud Billing, FinOps hub</td><td>OpenCost, Kubecost</td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Names as of November 2026; providers rename AI services often. Equivalents are close, not identical: check features, regions and limits for your use case.</p>
  <h2>Three reference stacks</h2>
  <div class="grid g3">
    <div class="card"><span class="tag" style="color:var(--blue)">Cloud-native</span><h3>All in one cloud</h3><p>Your main cloud's model service, managed RAG and agent runtime, behind its API gateway, with its identity, logging and cost tools. Fastest to production and easiest to govern; the trade-off is lock-in to one provider's models and services.</p></div>
    <div class="card"><span class="tag" style="color:var(--purple)">Portable</span><h3>Cloud plus open layers</h3><p>Cloud models and GPUs, but open components where switching matters: an open gateway (LiteLLM or Envoy), pgvector or OpenSearch, OpenTelemetry tracing, and an open agent framework on Kubernetes. More to run; much easier to move or add a second provider.</p></div>
    <div class="card"><span class="tag" style="color:var(--gray)">Sovereign</span><h3>On-prem or sovereign cloud</h3><p>Open-weight models on vLLM or NIM, Kubernetes with GPUs, Milvus or pgvector, Keycloak and Vault, Langfuse and Grafana. Full control and air-gap capable; you own every upgrade, and the newest frontier models may not be available.</p></div>
  </div>
  <h2>Choosing</h2>
  <div class="card tablewrap"><table>
    <tr><th>If this matters most</th><th>Lean towards</th></tr>
    <tr><td>Speed to production with a small team</td><td>Cloud-native, on the cloud you already use</td></tr>
    <tr><td>Access to a specific model family</td><td>The cloud that hosts it with the deployment type you need (several clouds host the same families)</td></tr>
    <tr><td>Avoiding lock-in, multi-provider resilience</td><td>Portable: open gateway, open tracing, open vector store</td></tr>
    <tr><td>Data must stay in your building or country</td><td>Sovereign: on-prem, or a cloud's sovereign or dedicated region</td></tr>
    <tr><td>Lowest cost at very high, steady volume</td><td>Self-hosted open models on committed GPUs or on-prem; check with the <a href="#hyperscaler-calc">calculators</a></td></tr>
  </table></div>
  <div class="callout">Decide the few things that are hard to change first: the identity model, the gateway, the tracing standard and where your data lives. Models, frameworks and vector stores are easier to swap later. See <a href="#ai-system-design">AI system design: six layers</a> and <a href="#reference-arch">Reference architecture</a>.</div>
</section>'''))

PAGES.append(('ai-tech-stack', 'hyperscaler-calc', 'amber', 'Hyperscaler provisioning calculators', '''
<section id="hyperscaler-calc" hidden style="--accent:var(--amber)">
  <span class="kicker">Architecture · Capacity planning</span>
  <h1>Hyperscaler provisioning calculators</h1>
  <p class="lead">Size AI capacity for an enterprise account before you talk to your cloud account team: <b>provisioned throughput</b> (Azure PTUs, Bedrock model units, Vertex AI GSUs) against pay-as-you-go, <b>GPUs</b> for self-hosted models, and a <b>cloud versus on-premises</b> cost of ownership. Walk the sizing steps.</p>
  <div data-flow="provflow" data-theme="soft"></div>
  <div class="callout"><b>All prices and per-unit throughput figures here are placeholders.</b> They vary by model, region, term and contract, and they change often. Replace them with figures from your provider's pricing page, capacity calculator or quote. The calculators do the arithmetic; they don't know your price.</div>
  <h2>1 · Provisioned throughput or pay-as-you-go</h2>
  <p class="muted">How many provisioned units does your peak need, and does reserving them beat paying per token?</p>
  <div class="card">
    <div class="ctlrow" style="margin-top:0">
      <label>Provider <select id="hpP"><option value="azure">Azure: PTUs</option><option value="bedrock">Amazon Bedrock: model units</option><option value="vertex">Vertex AI: GSUs</option></select></label>
      <label>Peak requests / min <input type="number" id="hpR" value="600" min="1" max="1000000"></label>
      <label>Input tokens / request <input type="number" id="hpI" value="2000" min="1" max="1000000"></label>
      <label>Output tokens / request <input type="number" id="hpO" value="400" min="1" max="200000"></label>
      <label>Headroom % <input type="number" id="hpH" value="20" min="0" max="200"></label>
      <label>Average load, % of peak <input type="number" id="hpA" value="40" min="1" max="100"></label>
    </div>
    <div class="ctlrow">
      <label>Tokens / min per unit <input type="number" id="hpT" value="2500" min="1"></label>
      <label>Output token weight <input type="number" id="hpW" value="4" min="1" max="20" step="0.5"></label>
      <label>Minimum units <input type="number" id="hpM" value="15" min="1"></label>
      <label>Step <input type="number" id="hpS" value="5" min="1"></label>
      <label>$ per unit-hour <input type="number" id="hpU" value="1" min="0" step="0.01"></label>
      <label>Pay-as-you-go $ / 1M input <input type="number" id="hpPi" value="2.5" min="0" step="0.01"></label>
      <label>$ / 1M output <input type="number" id="hpPo" value="10" min="0" step="0.01"></label>
    </div>
    <div id="hpout"></div>
    <p class="muted" id="hpnote" style="margin:6px 0 0;font-size:13px"></p>
  </div>
  <h2>2 · GPUs for a self-hosted model</h2>
  <p class="muted">How many GPUs a model needs to fit in memory and to keep up with your traffic, and what they cost.</p>
  <div class="card">
    <div class="ctlrow" style="margin-top:0">
      <label>Model <select id="hgM"><option value="8">8B dense</option><option value="32">32B dense</option><option value="70" selected>70B dense</option><option value="405">405B dense</option><option value="moe">120B mixture of experts (about 5B active)</option></select></label>
      <label>Weights <select id="hgQ"><option value="2">16-bit</option><option value="1" selected>8-bit</option><option value="0.5">4-bit</option></select></label>
      <label>KV cache <select id="hgK"><option value="2" selected>16-bit</option><option value="1">8-bit</option></select></label>
      <label>GPU <select id="hgG"><option value="h100">NVIDIA H100 · 80 GB</option><option value="h200" selected>NVIDIA H200 · 141 GB</option><option value="b200">NVIDIA B200 · 180 GB</option><option value="b300">NVIDIA B300 · 288 GB</option><option value="mi300x">AMD MI300X · 192 GB</option><option value="l40s">NVIDIA L40S · 48 GB</option></select></label>
    </div>
    <div class="ctlrow">
      <label>Context tokens / request <input type="number" id="hgC" value="8000" min="256" max="1000000"></label>
      <label>Concurrent requests <input type="number" id="hgN" value="64" min="1" max="100000"></label>
      <label>Output tokens / s needed <input type="number" id="hgT" value="3000" min="1"></label>
      <label>Measured tokens / s per GPU (0 = estimate) <input type="number" id="hgX" value="0" min="0"></label>
      <label>$ per GPU-hour <input type="number" id="hgP" value="6" min="0" step="0.1"></label>
      <label>Commitment discount % <input type="number" id="hgD" value="35" min="0" max="90"></label>
      <label>Average utilization % <input type="number" id="hgU" value="50" min="1" max="100"></label>
    </div>
    <div id="hgout"></div>
    <p class="muted" style="margin:6px 0 0;font-size:13px">Memory = weights + KV cache for every concurrent request at full context, with 10% of each GPU kept free. The throughput estimate is a rough planning figure that scales with active parameters; benchmark your model with your serving engine (for example vLLM) and enter the measured figure. Real deployments also need replicas in a second zone.</p>
  </div>
  <h2>3 · Cloud or on-premises: cost of ownership</h2>
  <p class="muted">The same GPUs rented in the cloud or bought and run in your own data center.</p>
  <div class="card">
    <div class="ctlrow" style="margin-top:0">
      <label>GPUs <input type="number" id="htG" value="16" min="1" max="100000"></label>
      <button class="b" id="htUse" type="button">Use the GPUs from calculator 2</button>
      <label>Years <select id="htN"><option value="3" selected>3</option><option value="4">4</option><option value="5">5</option></select></label>
    </div>
    <div class="ctlrow">
      <label>Cloud $ per GPU-hour <input type="number" id="htC" value="6" min="0" step="0.1"></label>
      <label>Commitment discount % <input type="number" id="htD" value="35" min="0" max="90"></label>
      <label>Cloud hours used / month <input type="number" id="htH" value="730" min="1" max="744"></label>
    </div>
    <div class="ctlrow">
      <label>Server price (8 GPUs), $ <input type="number" id="htS" value="400000" min="0" step="1000"></label>
      <label>Network &amp; storage, % of hardware <input type="number" id="htX" value="15" min="0" max="200"></label>
      <label>kW per server <input type="number" id="htK" value="12" min="0" step="0.5"></label>
      <label>PUE <input type="number" id="htE" value="1.3" min="1" max="3" step="0.05"></label>
      <label>$ per kWh <input type="number" id="htW" value="0.12" min="0" step="0.01"></label>
      <label>Space $ per server-month <input type="number" id="htF" value="2000" min="0" step="100"></label>
      <label>Operations staff (FTE) <input type="number" id="htO" value="1" min="0" step="0.25"></label>
      <label>$ per FTE-year <input type="number" id="htY" value="200000" min="0" step="1000"></label>
    </div>
    <div id="htout"></div>
    <p class="muted" style="margin:6px 0 0;font-size:13px">On-premises hardware is counted in full in the period, with no resale value; cloud cost scales with the hours you actually run. Not included: software licences and support, migration, financing costs, and the cost of capacity sitting idle while demand grows into it.</p>
  </div>
  <h2>Sizing checklist for the account team</h2>
  <div class="card tablewrap"><table>
    <tr><th>Bring</th><th>Why</th></tr>
    <tr><td>Peak and average requests per minute, per model and region</td><td>Sets provisioned units and quota requests</td></tr>
    <tr><td>Input and output tokens per request, and how much of the prompt repeats</td><td>Output tokens and caching change the size and price</td></tr>
    <tr><td>Latency targets: time to first token and tokens per second</td><td>Decides whether shared capacity is good enough</td></tr>
    <tr><td>Data residency per workload</td><td>Decides Global, Data Zone or Regional deployment, or cross-region inference</td></tr>
    <tr><td>12-month growth forecast and launch dates</td><td>Term length and when to request capacity</td></tr>
    <tr><td>Current cloud commitment and what counts towards it</td><td>Where buying a model or GPUs costs least overall</td></tr>
    <tr><td>Fallback plan: second region, second model</td><td>Avoids a single point of failure at the capacity layer</td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Use each provider's own sizing tools to confirm: the Azure provisioned throughput capacity calculator, Bedrock model-unit quotes from AWS, and Google's GSU estimator. See <a href="#ai-hosting">AI hosting</a>, <a href="#cost">LLM cost estimator</a> and <a href="#optimization">LLM optimization &amp; serving</a>.</p>
</section>'''))

for after, pid, color, label, html in PAGES:
    after_section(after, html)
    nav_after(after, pid, color, label)

append_to_section('ai-infrastructure', '''  <p class="muted" style="font-size:13px">Go deeper: <a href="#ai-hosting">AI hosting on-prem, AWS, Azure &amp; GCP</a> · <a href="#ai-tech-stack">Enterprise AI tech stack</a> · <a href="#hyperscaler-calc">Hyperscaler provisioning calculators</a></p>''')

# ---------------------------------------------------------------- diagrams
DEFS = r"""
DEFS.hosting={vb:[1000,320],title:'From an app to the capacity that serves it',nodes:[Q('app',15,125,'Apps & agents','one entry point','gray','Every app and agent calls models through the same gateway, never directly.',150,70),
 Q('gw',205,125,'AI gateway','auth · quotas · routing','blue','Authenticates with workload identity, applies per-team quotas and budgets, logs and routes.',160,70),
 Q('base',430,20,'Provisioned base','PTU · MU · GSU','green','Reserved capacity sized for the steady baseline: predictable latency, billed by the hour.',170,62),
 Q('burst',430,134,'Pay-as-you-go','overflow · new models','amber','Shared capacity for peaks, experiments and models without a reservation, billed per token.',170,62),
 Q('self',430,248,'Self-hosted','cloud GPUs · on-prem','purple','Open or fine-tuned models on your own GPUs, for data control or very high steady volume.',170,62),
 Q('fb',665,134,'Fallback','second region or model','pink','When a region or quota is full, the gateway retries in another region or on a tested second model.',160,62),
 Q('obs',860,134,'Observe & FinOps','tokens · cost · latency','teal','Every call is traced with team, model, tokens, cost and latency, for show-back and capacity planning.',130,70)],
 edges:[E('app','gw'),E('gw','base'),E('gw','burst',{l:'overflow'}),E('gw','self'),E('burst','fb',{dash:1}),E('base','obs',{dash:1}),E('fb','obs',{dash:1}),E('self','obs',{dash:1})],
 steps:[{title:'One entry point',n:['app'],t:'Apps and agents never call a model directly.'},{title:'The gateway',e:['app>gw'],t:'Identity, quotas, budgets, logging and routing in one place.'},{title:'Steady traffic',e:['gw>base'],t:'Provisioned capacity for the baseline.'},{title:'Peaks and experiments',e:['gw>burst'],t:'Overflow to pay-as-you-go instead of rejecting requests.'},{title:'Data control or scale',e:['gw>self'],t:'Self-hosted models in your cloud account or data center.'},{title:'Fallback',e:['burst>fb'],t:'A second region or model, tested before you need it.'},{title:'Measure everything',e:['base>obs','fb>obs','self>obs'],t:'Cost per team and feature, and the utilization of what you reserved.'}]};
DEFS.aistack={vb:[1000,320],title:'Enterprise AI tech stack',nodes:[Q('fd',10,30,'Foundations','identity · network · keys','gray','Landing zone, identity, private networking, secrets and keys.',150,70),
 Q('pf',175,30,'Compute platform','Kubernetes · GPUs','purple','Containers, GPUs or TPUs, and managed endpoints.',150,70),
 Q('md',340,30,'Models','API · self-hosted','blue','Provider models through Bedrock, Foundry or Vertex AI, and self-hosted open models.',150,70),
 Q('dt',505,30,'Data & retrieval','lake · vectors · docs','orange','Data platform, document processing, vector store and managed RAG.',150,70),
 Q('or',670,30,'Orchestration','runtime · tools · memory','green','Agent runtime, frameworks, tools, MCP servers and memory.',150,70),
 Q('ap',835,30,'Apps & channels','chat · APIs · workflows','teal','Assistants, copilots, APIs and automated workflows.',155,70),
 Q('gw',175,215,'Gateway & guardrails','quotas · safety','pink','One gateway with quotas and budgets, and guardrails on what goes in and out.',150,62),
 Q('ob',420,215,'Observe & evaluate','traces · evals','amber','OpenTelemetry tracing, evaluation, and cost per feature.',150,62),
 Q('gv',665,215,'Govern','catalog · FinOps','purple','Catalog and lineage, policies, cost management and audit.',150,62)],
 edges:[E('fd','pf'),E('pf','md'),E('md','dt'),E('dt','or'),E('or','ap'),E('gw','md',{dash:1}),E('ob','dt',{dash:1}),E('gv','or',{dash:1})],
 steps:[{title:'Foundations',n:['fd'],t:'Identity, private networking and keys come first.'},{title:'Compute',e:['fd>pf'],t:'Kubernetes with GPUs, or managed endpoints.'},{title:'Models',e:['pf>md'],t:'Provider APIs plus self-hosted open models.'},{title:'Data',e:['md>dt'],t:'Lakehouse, documents, vectors and retrieval.'},{title:'Orchestration',e:['dt>or'],t:'Agents, tools and memory.'},{title:'Apps',e:['or>ap'],t:'What users actually touch.'},{title:'Cross-cutting',e:['gw>md','ob>dt','gv>or'],t:'Gateway and guardrails, observability and evals, governance and cost run across every layer.'}]};
DEFS.provflow={vb:[1000,320],title:'Sizing AI capacity',nodes:[Q('dm',15,125,'Demand','requests · tokens','gray','Peak and average requests per minute, tokens in and out, per model and region.',150,70),
 Q('tp',200,125,'Peak tokens / min','plus headroom','blue','Peak requests times tokens per request, with output tokens weighted where the provider does.',160,70),
 Q('pv',420,20,'Provisioned units','PTU · MU · GSU','green','Peak tokens per minute divided by throughput per unit, rounded up to the minimum and step.',170,62),
 Q('gp',420,134,'GPUs','memory · throughput','purple','Enough GPU memory for weights and KV cache, and enough GPUs for the tokens per second.',170,62),
 Q('pg',420,248,'Pay-as-you-go','tokens x price','amber','Average tokens per month times the price per million tokens.',170,62),
 Q('cs',650,125,'Monthly cost','compare options','orange','Provisioned and GPU capacity cost the same whether busy or idle; pay-as-you-go follows use.',160,70),
 Q('dc',850,125,'Decide','commit · burst · TCO','teal','Commit to the steady base, burst the peaks, and compare cloud with on-premises over 3 to 5 years.',140,70)],
 edges:[E('dm','tp'),E('tp','pv'),E('tp','gp'),E('dm','pg',{curve:40}),E('pv','cs'),E('gp','cs'),E('pg','cs'),E('cs','dc')],
 steps:[{title:'Measure demand',n:['dm'],t:'Peak and average, per model and region.'},{title:'Peak tokens per minute',e:['dm>tp'],t:'Add headroom for growth and bursts.'},{title:'Provisioned units',e:['tp>pv'],t:'Divide by throughput per unit; round up to the minimum and step.'},{title:'Or GPUs',e:['tp>gp'],t:'Memory for weights and KV cache, then throughput.'},{title:'Or pay per token',e:['dm>pg'],t:'Average use times the token price.'},{title:'Compare',e:['pv>cs','gp>cs','pg>cs'],t:'Reserved capacity costs the same busy or idle.'},{title:'Decide',e:['cs>dc'],t:'Commit to the base, burst the peaks, check total cost of ownership.'}]};
""".strip('\n') + '\n'
rep('DEFS.idp={', DEFS + 'DEFS.idp={')

# ---------------------------------------------------------------- calculators
CALC = r"""
/* hyperscaler provisioning calculators */
(function(){const g=id=>document.getElementById(id);if(!g('hpout'))return;
 const num=(id,d)=>{const v=parseFloat(g(id).value);return isFinite(v)?v:d;};
 const usd=n=>'$'+Math.round(n).toLocaleString('en-US');
 const big=n=>n>=1e9?(n/1e9).toFixed(1)+'B':n>=1e6?(n/1e6).toFixed(1)+'M':n>=1e4?Math.round(n/1e3)+'k':Math.round(n).toLocaleString('en-US');
 const bar=(l,v,max,col,txt)=>`<div class="memrow" style="grid-template-columns:minmax(120px,210px) 1fr minmax(110px,170px)"><span>${l}</span><div class="membar" style="width:${Math.max(.5,Math.min(100,max>0?v/max*100:0))}%;background:var(--${col})"></div><b class="mono">${txt}</b></div>`;
 /* 1 · provisioned throughput */
 const PV={azure:{u:'PTUs',t:2500,w:4,m:15,s:5,c:1,i:2.5,o:10,n:'Azure: Global and Data Zone deployments start at 15 PTUs, in steps of 5; regional deployments start higher. Throughput per PTU and how much output tokens count depend on the model: the example (2,500 tokens/min, output counted 4 times) is a GPT-4o-class figure. The price is the hourly rate; monthly and yearly reservations cost much less per hour. Check the per-model table and the capacity calculator.'},
  bedrock:{u:'model units',t:50000,w:1,m:1,s:1,c:25,i:3,o:15,n:'Bedrock: throughput per model unit depends on the model and is given with your quote; the figure here is a placeholder. Request model-unit quota from AWS Support first. Terms: none, 1 month or 6 months; longer terms cost less per hour.'},
  vertex:{u:'GSUs',t:161400,w:1,m:1,s:1,c:3,i:0.3,o:2.5,n:'Vertex AI: throughput per GSU depends on the model; the example is about 2,690 tokens/s for a Gemini Flash-class model. Some models count output tokens at a higher rate. Use Google’s GSU estimator; requests over your order return 429 unless you allow pay-as-you-go overflow.'}};
 function setP(){const p=PV[g('hpP').value];g('hpT').value=p.t;g('hpW').value=p.w;g('hpM').value=p.m;g('hpS').value=p.s;g('hpU').value=p.c;g('hpPi').value=p.i;g('hpPo').value=p.o;hp();}
 function hp(){const p=PV[g('hpP').value],R=num('hpR',0),I=num('hpI',0),O=num('hpO',0),H=num('hpH',0),A=Math.min(100,Math.max(1,num('hpA',40))),T=Math.max(1,num('hpT',1)),W=Math.max(1,num('hpW',1)),M=Math.max(1,num('hpM',1)),S=Math.max(1,num('hpS',1)),U=num('hpU',0),Pi=num('hpPi',0),Po=num('hpPo',0);
  const peak=R*(I+O*W)*(1+H/100),units=Math.max(M,Math.ceil(peak/T/S)*S),prov=units*U*730;
  const avgR=R*A/100,tin=avgR*I*60*730,tout=avgR*O*60*730,payg=tin/1e6*Pi+tout/1e6*Po,mx=Math.max(prov,payg),use=peak>0?Math.min(100,(peak/(1+H/100))*A/100/(units*T)*100):0;
  const be=payg>0?A*prov/payg:Infinity;
  let v;if(!(payg>0)||!(prov>0))v='Enter prices to compare.';else if(prov<payg)v=`<b style="color:var(--green)">Provisioned costs ${Math.round((1-prov/payg)*100)}% less</b> than pay-as-you-go at this load. It pays off whenever average traffic stays above about <b>${Math.max(1,Math.round(be))}% of peak</b>.`;else if(be<=100)v=`<b style="color:var(--amber)">Pay-as-you-go costs ${Math.round((1-payg/prov)*100)}% less</b> at this load. Provisioned pays off once average traffic is above about <b>${Math.round(be)}% of peak</b>, or if you need guaranteed capacity and steady latency.`;else v=`<b style="color:var(--amber)">Pay-as-you-go is cheaper at any load</b> with these prices. Buy provisioned capacity only for guaranteed throughput and steady latency, or negotiate the unit price.`;
  g('hpout').innerHTML=`<p style="margin:4px 0 8px">Peak demand <b class="mono">${big(peak)}</b> tokens/min (weighted, with headroom) → <b class="mono">${units.toLocaleString('en-US')} ${p.u}</b>, about <b>${Math.round(use)}%</b> used on average.</p>`+bar('Provisioned, per month',prov,mx,'green',usd(prov))+bar('Pay-as-you-go, per month',payg,mx,'amber',usd(payg))+`<p style="margin:8px 0 0">${v} Monthly tokens at average load: ${big(tin)} in, ${big(tout)} out.</p>`;
  g('hpnote').textContent=p.n;}
 g('hpP').onchange=setP;['hpR','hpI','hpO','hpH','hpA','hpT','hpW','hpM','hpS','hpU','hpPi','hpPo'].forEach(id=>{g(id).oninput=hp;g(id).onchange=hp;});
 /* 2 · GPU sizing */
 const MD={'8':{p:8,a:8,l:32,k:8,d:128},'32':{p:32,a:32,l:64,k:8,d:128},'70':{p:70,a:70,l:80,k:8,d:128},'405':{p:405,a:405,l:126,k:8,d:128},moe:{p:117,a:5.1,l:36,k:8,d:64}};
 const GP={h100:{m:80,f:1,n:'H100'},h200:{m:141,f:1.4,n:'H200'},b200:{m:180,f:2.2,n:'B200'},b300:{m:288,f:2.8,n:'B300'},mi300x:{m:192,f:1.2,n:'MI300X'},l40s:{m:48,f:.35,n:'L40S'}};
 let lastGpus=0;
 function hg(){const m=MD[g('hgM').value],q=+g('hgQ').value,kb=+g('hgK').value,gp=GP[g('hgG').value],C=Math.max(1,num('hgC',1)),N=Math.max(1,num('hgN',1)),T=Math.max(1,num('hgT',1)),X=num('hgX',0),P=num('hgP',0),D=Math.min(90,Math.max(0,num('hgD',0))),U=Math.min(100,Math.max(1,num('hgU',50)));
  const w=m.p*q,kvTok=2*m.l*m.k*m.d*kb,kv=kvTok*C*N/1e9,usable=gp.m*0.9;
  let tp=1;while(tp<64&&tp*usable<w*1.15)tp*=2;
  const memG=Math.ceil((w+kv)/usable),est=Math.round(30000/m.a*gp.f),per=X>0?X:est,thrG=Math.ceil(T/per);
  let gpus=Math.max(memG,thrG,tp);gpus=Math.ceil(gpus/tp)*tp;lastGpus=gpus;
  const nodes=Math.ceil(gpus/8),month=gpus*P*(1-D/100)*730,perM=month/(T*U/100*3600*730/1e6),mx=Math.max(w+kv,gpus*gp.m);
  g('hgout').innerHTML=bar('Weights',w,mx,'purple',w.toFixed(0)+' GB')+bar('KV cache at full load',kv,mx,'blue',kv.toFixed(0)+' GB')+bar(`GPU memory (${gpus} x ${gp.n})`,gpus*gp.m,mx,'gray',(gpus*gp.m).toLocaleString('en-US')+' GB')+
   `<p style="margin:8px 0 0"><b>${gpus} GPUs</b> (${nodes} server${nodes>1?'s':''} of 8): ${memG} for memory, ${thrG} for throughput at ${per.toLocaleString('en-US')} tokens/s per GPU${X>0?'':' (estimate)'}, in ${gpus/tp} cop${gpus/tp>1?'ies':'y'} of the model across ${tp} GPU${tp>1?'s':''} each.${tp>8?' <b style="color:var(--pink)">Each copy spans more than one 8-GPU server: you need multi-node serving and a fast interconnect, or a bigger GPU or smaller precision.</b>':''}</p>`+
   `<p style="margin:6px 0 0">About <b>${usd(month)}</b> a month after the commitment discount, or <b>$${perM<10?perM.toFixed(2):Math.round(perM).toLocaleString('en-US')}</b> per million output tokens at ${U}% average utilization. Compare with the pay-as-you-go price in calculator 1.</p>`;}
 ['hgM','hgQ','hgK','hgG'].forEach(id=>g(id).onchange=hg);['hgC','hgN','hgT','hgX','hgP','hgD','hgU'].forEach(id=>{g(id).oninput=hg;g(id).onchange=hg;});
 /* 3 · cloud vs on-premises */
 function ht(){const G=Math.max(1,num('htG',1)),Y=+g('htN').value,C=num('htC',0),D=Math.min(90,Math.max(0,num('htD',0))),H=Math.min(744,Math.max(1,num('htH',730))),S=num('htS',0),X=num('htX',0),K=num('htK',0),E=Math.max(1,num('htE',1)),W=num('htW',0),F=num('htF',0),O=num('htO',0),Yc=num('htY',0);
  const rate=G*C*(1-D/100)*12*Y,cloud=rate*H,sv=Math.ceil(G/8),hw=sv*S*(1+X/100),pw=sv*K*E*8760*Y*W,sp=sv*F*12*Y,ops=O*Yc*Y,on=hw+pw+sp+ops,mx=Math.max(cloud,on);
  const beH=rate>0?on/rate:Infinity,beP=beH/730*100;
  const v=cloud<on?`<b style="color:var(--blue)">Cloud costs ${Math.round((1-cloud/on)*100)}% less</b> over ${Y} years at ${H} hours a month.`:`<b style="color:var(--green)">On-premises costs ${Math.round((1-on/cloud)*100)}% less</b> over ${Y} years at ${H} hours a month.`;
  g('htout').innerHTML=bar(`Cloud, ${Y} years`,cloud,mx,'blue',usd(cloud))+bar(`On-premises, ${Y} years`,on,mx,'green',usd(on))+
   `<p style="margin:8px 0 0">${v} On-premises breaks even when the cloud GPUs would run more than <b>${isFinite(beP)?(beP>100?'100% of the time (it never does at these prices)':Math.round(beP)+'% of the time ('+Math.round(beH)+' hours a month)'):'n/a'}</b>.</p><p class="muted" style="margin:6px 0 0;font-size:13px">On-premises: ${sv} server${sv>1?'s':''}; hardware ${usd(hw)}, power ${usd(pw)}, space ${usd(sp)}, people ${usd(ops)}.</p>`;}
 ['htG','htC','htD','htH','htS','htX','htK','htE','htW','htF','htO','htY'].forEach(id=>{g(id).oninput=ht;g(id).onchange=ht;});g('htN').onchange=ht;
 g('htUse').onclick=()=>{if(lastGpus){g('htG').value=lastGpus;ht();}};
 hp();g('hpnote').textContent=PV.azure.n;hg();ht();})();
"""
rep('/* governance calc */', CALC.strip('\n') + '\n/* governance calc */')

rep('.pb-d #pbFlow{margin:10px 0}', '.pb-d #pbFlow{margin:10px 0}#hyperscaler-calc select{width:auto;max-width:100%}')

# ---------------------------------------------------------------- data
rep(" dun:['Dunlosky et al.", " awspt:['Amazon Bedrock, Provisioned Throughput','https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html'],azptu:['Microsoft Foundry, provisioned throughput','https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput'],gcppt:['Vertex AI, Provisioned Throughput','https://docs.cloud.google.com/vertex-ai/generative-ai/docs/use-provisioned-throughput'],awsgen:['AWS Well-Architected Generative AI Lens','https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.html'],azwaf:['Azure Well-Architected Framework, AI workloads','https://learn.microsoft.com/azure/well-architected/ai/'],gcpwaf:['Google Cloud Well-Architected Framework, AI and ML perspective','https://cloud.google.com/architecture/framework/perspectives/ai-ml'],\n dun:['Dunlosky et al.")
rep("'hitl-controls':['euai','rmf','owasp'],", "'hitl-controls':['euai','rmf','owasp'],\n 'ai-hosting':['awsgen','azwaf','gcpwaf'],'ai-tech-stack':['awsgen','azwaf','gcpwaf','otel'],'hyperscaler-calc':['awspt','azptu','gcppt','vllm','finops'],")
rep("const REVIEW={", "const REVIEW={'ai-hosting':['2026-11-30','Provider service and instance names, deployment types, commitment programs'],'ai-tech-stack':['2026-11-30','Service names per provider (renamed often)'],'hyperscaler-calc':['2026-11-30','Provisioned-throughput minimums, steps and terms; GPU memory sizes'],")
rep("const CHANGES=[", "const CHANGES=[{v:'25',d:'2026-11-30',t:'AI hosting, enterprise tech stack and provisioning calculators',items:['New page: AI hosting on-prem, AWS, Azure and Google Cloud: four hosting models, the four platforms, ten best practices and enterprise account setup','New page: enterprise AI tech stack, 18 layers mapped across AWS, Azure, Google Cloud and open source, with three reference stacks','New calculators: provisioned throughput (PTUs, model units, GSUs) versus pay-as-you-go, GPUs for self-hosted models, and cloud versus on-premises cost of ownership','5 new AI Acumen terms']},")
rep("'usecase-roi','ai-budget','ai-infrastructure','ai-value'", "'usecase-roi','ai-budget','ai-infrastructure','ai-hosting','ai-value'")
rep("'decide','reference-arch','ai-system-design',", "'decide','reference-arch','ai-system-design','ai-tech-stack',")

NEW_TERMS = r"""['Provisioned throughput','infra',2,'Capacity reserved for one model and billed by the hour (PTUs on Azure, model units on Bedrock, GSUs on Vertex AI), for steady latency and guaranteed throughput.','d','hyperscaler-calc'],
['Landing zone','infra',2,'A ready-made cloud foundation (accounts or subscriptions, networking, identity, policies, logging) that every workload, AI included, is deployed into.','d','ai-hosting'],
['Committed spend agreement','biz',2,'A contract to spend a set amount with a cloud provider over one or more years in return for discounts, such as Azure MACC or an AWS private pricing agreement.','d','ai-hosting'],
['Spillover','infra',3,'Sending traffic that exceeds provisioned capacity to pay-as-you-go capacity instead of rejecting it.','d','ai-hosting'],
['Tensor parallelism','infra',3,'Splitting each layer of a model across several GPUs so a model too big for one GPU can run; it needs fast links between the GPUs.','d','hyperscaler-calc'],
"""
i = s.index('const AC=[')
j = s.index('\n];', i)
s = s[:j] + '\n' + NEW_TERMS.rstrip('\n').rstrip(',') + ',' + s[j:]

SRC.write_text(s, encoding='utf-8')
print('applied: 3 pages, 3 calculators,', len(NEW_TERMS.strip().splitlines()), 'terms')
