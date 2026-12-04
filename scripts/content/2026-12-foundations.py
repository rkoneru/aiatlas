"""
Content update (2026-12-04): the first and third stages of the AI engineer roadmap get their own
pages. Until now they were the only roadmap stages without one.

- /prog-fundamentals/  Programming fundamentals for AI (2-4 weeks): Python basics, OOP, data
  structures & algorithms, Git & GitHub, SQL basics. With a complexity ("how long will it take")
  calculator.
- /data-analysis/      Data analysis for AI (2-4 weeks): NumPy, Pandas, data cleaning,
  visualization (Matplotlib, Seaborn, Plotly), EDA. With a DataFrame memory calculator.

Both go in the "Models & ML" menu group before ML fundamentals, each with a diagram, a week-by-week
plan, code examples, practice projects and a readiness checklist. The roadmap links each stage to
its page, the All calculators page counts the two new calculators, and four glossary terms are added.

    python3 scripts/content/2026-12-foundations.py
"""
import re, sys, pathlib

SRC = pathlib.Path(__file__).resolve().parents[2] / 'source' / 'atlas.html'
s = SRC.read_text(encoding='utf-8')

if 'id="prog-fundamentals"' in s:
    sys.exit('already applied')

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'expected {count} match(es), found {n}: {old[:90]!r}')
    s = s.replace(old, new)

def before_section(page_id, html):
    global s
    i = s.index(f'<section id="{page_id}"')
    s = s[:i] + html.strip('\n') + '\n' + s[i:]

def nav_before(page_id, new_id, color, label):
    global s
    m = re.search(r'<li><a href="#' + re.escape(page_id) + r'"[^\n]*?</a></li>', s)
    if not m:
        sys.exit('nav item not found: ' + page_id)
    line_start = s.rfind('\n', 0, m.start()) + 1
    indent = s[line_start:m.start()]
    li = f'<li><a href="#{new_id}" style="--c:var(--{color})" title="{label}"><i></i>{label}</a></li>'
    s = s[:line_start] + indent + li + '\n' + s[line_start:]

PROG = r'''
<section id="prog-fundamentals" hidden style="--accent:var(--blue)">
  <span class="kicker">Models &amp; ML · Roadmap stage 1</span>
  <h1>Programming fundamentals for AI</h1>
  <p class="lead">The first stage of the <a href="#roadmaps">AI engineer roadmap</a>, about <b>2–4 weeks</b>. You need enough programming to read and write the code every later stage uses: <b>Python</b>, a little <b>object-oriented design</b>, the <b>data structures and algorithms</b> that decide whether code is fast, <b>Git and GitHub</b> to keep and share your work, and enough <b>SQL</b> to get data out of a database. Walk the stage from first script to first project.</p>
  <div data-flow="progpath" data-theme="soft"></div>
  <h2>Week-by-week plan</h2>
  <div class="card tablewrap"><table>
    <tr><th>Week</th><th>Learn</th><th>Practice</th><th>Done when</th></tr>
    <tr><td><b>1</b></td><td>Python basics: types, control flow, functions, files, errors, virtual environments</td><td>Small scripts: a file renamer, a CSV summarizer</td><td>You can write a 50-line script without copying from a tutorial</td></tr>
    <tr><td><b>2</b></td><td>Data structures, complexity, OOP: classes, dataclasses, composition</td><td>Rewrite a slow script with the right structure; model a small domain with classes</td><td>You can say why a dict lookup beats a list search</td></tr>
    <tr><td><b>3</b></td><td>Git and GitHub: commits, branches, pull requests; SQL: select, filter, group, join</td><td>Put every exercise in a repository; answer ten questions about a sample database</td><td>You open a pull request and write a three-table join</td></tr>
    <tr><td><b>4</b> (optional)</td><td>Algorithms that matter for AI: hashing, heaps, graphs, recursion; testing with pytest</td><td>A first project, tested and on GitHub</td><td>Someone else can clone and run it from the README</td></tr>
  </table></div>
  <h2>Python basics</h2>
  <div class="grid g2">
    <div class="card"><h3>The core</h3><ul style="margin:0;padding-left:18px"><li>Types: int, float, str, bool, None; lists, tuples, dicts, sets</li><li>Control flow: if, for, while; comprehensions</li><li>Functions: arguments, defaults, return values, scope</li><li>Files and JSON; error handling with try / except</li><li>Modules and packages; the standard library (pathlib, json, csv, collections, itertools)</li></ul></div>
    <div class="card"><h3>Habits that pay off in AI work</h3><ul style="margin:0;padding-left:18px"><li>One <b>virtual environment</b> per project, with dependencies pinned in a file</li><li><b>Type hints</b>: they document your code and let tools catch mistakes</li><li>Read data in streams, not all at once, when files are large</li><li>Keep secrets such as API keys in environment variables, never in code</li><li>Format and lint automatically (for example ruff)</li></ul></div>
  </div>
  <pre class="code">import json
from collections import Counter
from pathlib import Path

def top_words(path: Path, n: int = 5) -&gt; list[tuple[str, int]]:
    """The n most common words in a text file."""
    words = path.read_text(encoding="utf-8").lower().split()
    return Counter(words).most_common(n)

if __name__ == "__main__":
    result = top_words(Path("notes.txt"))
    print(json.dumps(result, indent=2))</pre>
  <h2>Object-oriented programming</h2>
  <div class="grid g2">
    <div class="card"><h3>What you need</h3><p>Classes bundle data with the functions that act on it. In AI code you'll mostly meet them as <b>model wrappers</b>, <b>tool definitions</b>, <b>configuration objects</b> and framework base classes (a PyTorch <code>nn.Module</code>, a scikit-learn estimator). Learn classes and methods, <code>__init__</code>, properties, <b>dataclasses</b> for plain data, and inheritance.</p></div>
    <div class="card"><h3>Keep it light</h3><p>Prefer <b>composition</b> (an object holds others) over deep inheritance trees, plain functions where no state is needed, and dataclasses or typed dictionaries for records. Most data and ML code is a pipeline of functions with a few small classes, not a class hierarchy.</p></div>
  </div>
  <pre class="code">from dataclasses import dataclass

@dataclass
class Document:
    id: str
    text: str
    source: str

class Retriever:
    def __init__(self, docs: list[Document]):
        self.docs = {d.id: d for d in docs}   # dict: lookup by id in constant time

    def search(self, query: str, k: int = 3) -&gt; list[Document]:
        hits = [d for d in self.docs.values() if query.lower() in d.text.lower()]
        return hits[:k]</pre>
  <h2>Data structures &amp; algorithms</h2>
  <p>The right structure turns an hour into a second. Know what each operation costs, written in <b>Big-O</b> notation: how the work grows as the data grows.</p>
  <div class="card tablewrap"><table>
    <tr><th>Structure</th><th>Look up / check membership</th><th>Add</th><th>Use it for</th></tr>
    <tr><td><b>list</b></td><td>O(n) search; O(1) by index</td><td>O(1) at the end</td><td>Ordered items, batches</td></tr>
    <tr><td><b>dict</b></td><td>O(1) by key</td><td>O(1)</td><td>Lookups, counting, caches, ids to records</td></tr>
    <tr><td><b>set</b></td><td>O(1)</td><td>O(1)</td><td>De-duplicating, "have I seen this?"</td></tr>
    <tr><td><b>deque</b></td><td>O(n)</td><td>O(1) at either end</td><td>Queues, sliding windows, breadth-first search</td></tr>
    <tr><td><b>heap</b> (heapq)</td><td>O(1) smallest</td><td>O(log n)</td><td>Top-k results, priority queues, schedulers</td></tr>
  </table></div>
  <div class="grid g2">
    <div class="card"><h3>Algorithms you'll actually use</h3><ul style="margin:0;padding-left:18px"><li><b>Sorting</b> and <b>binary search</b> (O(n log n), then O(log n) lookups)</li><li><b>Hashing</b>: de-duplicating documents, caching results</li><li><b>Top-k with a heap</b>: the best k of millions of scores without sorting them all</li><li><b>Graphs</b>: breadth-first and depth-first search, for dependencies, knowledge graphs and agent plans</li><li><b>Recursion</b> and <b>dynamic programming</b>: edit distance, sequence alignment</li></ul></div>
    <div class="card"><h3>How to practise</h3><p>Solve a few problems a week on arrays, hashing, two pointers, stacks, trees and graphs. Time yourself, then read other solutions. For AI work, care more about choosing the right structure and spotting an accidental O(n²) loop than about puzzle tricks. Then learn to replace Python loops with <a href="#data-analysis">NumPy and Pandas</a> operations.</p></div>
  </div>
  <h3>How long will it take?</h3>
  <div class="card">
    <div class="ctlrow" style="margin-top:0">
      <label>Items (n) <input type="number" id="boN" value="1000000" min="1"></label>
      <label>Algorithm <select id="boC"><option value="1">O(1): dict lookup</option><option value="log">O(log n): binary search</option><option value="n">O(n): one loop</option><option value="nlogn" selected>O(n log n): sort</option><option value="n2">O(n²): loop in a loop</option><option value="n3">O(n³): three nested loops</option></select></label>
      <label>Speed <select id="boS"><option value="1e7" selected>Python loop: about 10 million steps/s</option><option value="1e9">NumPy or C: about 1 billion steps/s</option></select></label>
    </div>
    <div id="boOut"></div>
  </div>
  <h2>Git &amp; GitHub</h2>
  <div class="grid g2">
    <div class="card"><h3>The everyday workflow</h3><ol style="margin:0;padding-left:20px"><li>Clone the repository, or <code>git init</code> a new one</li><li>Create a branch for each change</li><li>Commit small steps with clear messages</li><li>Push, and open a pull request on GitHub</li><li>Review, let the checks run, merge</li></ol><p style="margin:10px 0 0">Also learn to read <code>git status</code> and <code>git diff</code>, undo a change, and resolve a merge conflict.</p></div>
    <div class="card"><h3>For AI projects</h3><ul style="margin:0;padding-left:18px"><li>A <code>.gitignore</code> for data, model weights, notebooks' outputs and <code>.env</code> files: never commit secrets or large files</li><li>Large files and datasets in object storage or a data versioning tool, not in Git</li><li>A README that says how to install, run and test</li><li>GitHub Actions to run tests on every pull request</li></ul></div>
  </div>
  <pre class="code">git switch -c add-retriever        # new branch
git add retriever.py tests/         # stage the change
git commit -m "Add keyword retriever with tests"
git push -u origin add-retriever    # then open a pull request on GitHub</pre>
  <h2>SQL basics</h2>
  <div class="grid g2">
    <div class="card"><h3>What to learn</h3><ul style="margin:0;padding-left:18px"><li><code>SELECT</code>, <code>WHERE</code>, <code>ORDER BY</code>, <code>LIMIT</code></li><li><code>GROUP BY</code> with <code>COUNT</code>, <code>SUM</code>, <code>AVG</code>; <code>HAVING</code></li><li><code>JOIN</code>: inner and left joins, and what happens to unmatched rows</li><li>Subqueries and common table expressions (<code>WITH</code>)</li><li>Window functions: running totals, ranking, previous row</li></ul></div>
    <div class="card"><h3>Where SQL shows up in AI</h3><p>Pulling training and evaluation data, building feature tables, logging model outputs, checking an AI system's results against the source of truth, and text-to-SQL agents whose queries you'll need to read and verify. PostgreSQL with the pgvector extension also stores embeddings for <a href="#vector-search">vector search</a>.</p></div>
  </div>
  <pre class="code">-- Customers with the most support tickets last month, and their latest ticket date
WITH recent AS (
  SELECT customer_id, created_at
  FROM tickets
  WHERE created_at &gt;= DATE '2026-11-01' AND created_at &lt; DATE '2026-12-01'
)
SELECT c.name, COUNT(*) AS tickets, MAX(r.created_at) AS latest
FROM recent r
JOIN customers c ON c.id = r.customer_id
GROUP BY c.name
ORDER BY tickets DESC
LIMIT 10;</pre>
  <h2>Practice projects</h2>
  <div class="grid g3">
    <div class="card"><h3>Log analyzer</h3><p>Read a large log file line by line, count errors by type and hour with dictionaries, write a JSON report. Add tests.</p></div>
    <div class="card"><h3>Book tracker</h3><p>Classes for books and readers, data in SQLite, a small command-line interface. Queries for "most read this month" and "unread by genre".</p></div>
    <div class="card"><h3>Document de-duplicator</h3><p>Hash every file in a folder to find duplicates, then use a set of word shingles to find near-duplicates. Compare the speed of a list and a set.</p></div>
  </div>
  <div class="callout"><b>Ready for the next stage when you can:</b> write and test a small Python program on your own; pick a data structure and say what it costs; use branches and pull requests; and write a query with a join and a group by. Next: <a href="#roadmaps">Mathematics for AI</a>, then <a href="#data-analysis">Data analysis</a>.</div>
  <p class="muted" style="font-size:13px">Go deeper: the <a href="https://docs.python.org/3/tutorial/">Python tutorial</a>, the <a href="https://git-scm.com/book/en/v2">Pro Git book</a> and the <a href="https://www.postgresql.org/docs/current/tutorial.html">PostgreSQL tutorial</a>.</p>
</section>
'''

DATA = r'''
<section id="data-analysis" hidden style="--accent:var(--green)">
  <span class="kicker">Models &amp; ML · Roadmap stage 3</span>
  <h1>Data analysis for AI</h1>
  <p class="lead">The third stage of the <a href="#roadmaps">AI engineer roadmap</a>, about <b>2–4 weeks</b>. Before any model, you need to load data, clean it, look at it and say what it shows. Learn <b>NumPy</b> for fast arrays, <b>Pandas</b> for tables, <b>data cleaning</b>, <b>visualization</b> with Matplotlib, Seaborn and Plotly, and <b>exploratory data analysis</b> (EDA). Walk one dataset from raw file to findings.</p>
  <div data-flow="edaflow" data-theme="soft"></div>
  <h2>Week-by-week plan</h2>
  <div class="card tablewrap"><table>
    <tr><th>Week</th><th>Learn</th><th>Practice</th><th>Done when</th></tr>
    <tr><td><b>1</b></td><td>NumPy: arrays, dtypes, vectorization, broadcasting, axes; Jupyter notebooks</td><td>Rewrite three Python loops as array operations; time both</td><td>You reach for array operations before loops</td></tr>
    <tr><td><b>2</b></td><td>Pandas: loading, selecting, filtering, groupby, merge, pivot, dates</td><td>Answer twenty questions about one real dataset</td><td>You can join two tables and summarize by group without looking it up</td></tr>
    <tr><td><b>3</b></td><td>Cleaning and visualization: missing values, duplicates, outliers, types; Matplotlib, Seaborn, Plotly</td><td>Clean a messy dataset and chart what changed</td><td>Every cleaning step is in code and can be re-run</td></tr>
    <tr><td><b>4</b> (optional)</td><td>EDA end to end, and presenting findings</td><td>A notebook and a one-page summary of five findings</td><td>Someone else can follow your notebook and agree with your conclusions</td></tr>
  </table></div>
  <h2>NumPy</h2>
  <div class="grid g2">
    <div class="card"><h3>Why it matters</h3><p>NumPy arrays hold numbers of one type in one block of memory, and operations on them run in compiled code: often 10 to 100 times faster than a Python loop. Every ML library builds on the same ideas, and PyTorch tensors behave almost the same way.</p></div>
    <div class="card"><h3>What to learn</h3><ul style="margin:0;padding-left:18px"><li>Creating arrays; shapes and <b>dtypes</b></li><li>Indexing, slicing and boolean masks</li><li><b>Vectorization</b>: whole-array operations instead of loops</li><li><b>Broadcasting</b>: combining arrays of different shapes</li><li>Aggregations along an <b>axis</b>; reshaping; random numbers; matrix multiplication</li></ul></div>
  </div>
  <pre class="code">import numpy as np

scores = np.array([[0.2, 0.9, 0.4],
                   [0.7, 0.1, 0.8]])          # shape (2, 3)
weights = np.array([0.5, 0.3, 0.2])           # shape (3,)

weighted = scores * weights                    # broadcasting: (2, 3) * (3,)
row_totals = weighted.sum(axis=1)              # one total per row
best = scores.argmax(axis=1)                   # index of the top score per row
normalized = (scores - scores.mean()) / scores.std()</pre>
  <h2>Pandas</h2>
  <div class="grid g2">
    <div class="card"><h3>What to learn</h3><ul style="margin:0;padding-left:18px"><li><code>DataFrame</code> and <code>Series</code>; reading CSV, Excel, Parquet and SQL</li><li>Selecting with <code>loc</code> and <code>iloc</code>; filtering with conditions</li><li><code>groupby</code> with aggregations; <code>merge</code>; <code>pivot_table</code></li><li>Dates: parsing, time zones, <code>resample</code></li><li>Text columns with the <code>.str</code> methods</li></ul></div>
    <div class="card"><h3>Habits</h3><ul style="margin:0;padding-left:18px"><li>Avoid looping over rows; use column operations</li><li>Set dtypes on load (categories, dates, nullable integers) to save memory and catch errors</li><li>Prefer Parquet to CSV for anything you'll reload</li><li>Chain steps into one readable pipeline, and keep the raw data untouched</li><li>For data bigger than memory, look at Polars or DuckDB</li></ul></div>
  </div>
  <pre class="code">import pandas as pd

orders = pd.read_csv("orders.csv", parse_dates=["ordered_at"],
                     dtype={"country": "category"})
customers = pd.read_parquet("customers.parquet")

monthly = (
    orders
    .merge(customers, on="customer_id", how="left", validate="many_to_one")
    .assign(month=lambda d: d["ordered_at"].dt.to_period("M"))
    .groupby(["month", "segment"], observed=True)
    .agg(revenue=("amount", "sum"), orders=("order_id", "nunique"))
    .reset_index()
)</pre>
  <h3>How much memory will it take?</h3>
  <div class="card">
    <div class="ctlrow" style="margin-top:0">
      <label>Rows <input type="number" id="dmR" value="1000000" min="1"></label>
      <label>Numeric columns <input type="number" id="dmN" value="10" min="0"></label>
      <label>Numeric type <select id="dmB"><option value="8" selected>64-bit (default)</option><option value="4">32-bit</option><option value="1">8-bit or boolean</option></select></label>
      <label>Text columns <input type="number" id="dmS" value="3" min="0"></label>
      <label>Average text length <input type="number" id="dmL" value="12" min="1"></label>
      <label>Distinct values per text column <input type="number" id="dmU" value="50" min="1"></label>
    </div>
    <div id="dmOut"></div>
    <p class="muted" style="margin:6px 0 0;font-size:13px">Approximate: a Python string object costs about 49 bytes plus one byte per ASCII character, plus an 8-byte pointer per cell. Check real usage with <code>df.memory_usage(deep=True)</code>.</p>
  </div>
  <h2>Data cleaning</h2>
  <div class="card tablewrap"><table>
    <tr><th>Problem</th><th>Find it</th><th>Typical fix</th></tr>
    <tr><td><b>Missing values</b></td><td><code>isna().mean()</code> per column</td><td>Drop, fill with a sensible value, or add a "was missing" flag; never fill silently</td></tr>
    <tr><td><b>Duplicates</b></td><td><code>duplicated()</code> on the key columns</td><td>Keep the latest or merge; ask why they exist</td></tr>
    <tr><td><b>Wrong types</b></td><td><code>dtypes</code>; numbers stored as text</td><td>Convert with <code>to_numeric</code> / <code>to_datetime</code>, flagging failures</td></tr>
    <tr><td><b>Inconsistent categories</b></td><td><code>value_counts()</code></td><td>Normalize case and spacing; map synonyms ("UK", "U.K.", "United Kingdom")</td></tr>
    <tr><td><b>Outliers</b></td><td>Box plots; values beyond 1.5 × the interquartile range</td><td>Check whether they're errors or real; cap, remove or keep with a note</td></tr>
    <tr><td><b>Dates and time zones</b></td><td>Mixed formats; times without a zone</td><td>Parse explicitly; store in UTC</td></tr>
    <tr><td><b>Leakage</b></td><td>Columns that would only be known after the outcome</td><td>Remove them before modelling</td></tr>
  </table></div>
  <p class="muted" style="font-size:13px">Keep every step in code, in order, so the cleaning can be re-run on new data. See <a href="#data-readiness">Data readiness</a> for checking sources before a project.</p>
  <h2>Visualization</h2>
  <div class="card tablewrap"><table>
    <tr><th>Question</th><th>Chart</th></tr>
    <tr><td>How is one variable distributed?</td><td>Histogram, box plot</td></tr>
    <tr><td>How do two numbers relate?</td><td>Scatter plot (with a trend line)</td></tr>
    <tr><td>How does something change over time?</td><td>Line chart</td></tr>
    <tr><td>How do groups compare?</td><td>Bar chart (sorted), box plots side by side</td></tr>
    <tr><td>How do many numbers correlate?</td><td>Correlation heatmap</td></tr>
    <tr><td>What share is each part?</td><td>Stacked bar; a pie chart only for two or three parts</td></tr>
  </table></div>
  <div class="grid g3">
    <div class="card"><span class="tag" style="color:var(--blue)">Matplotlib</span><h3>Full control</h3><p>The foundation the others build on. Use it to fine-tune any chart for a report.</p></div>
    <div class="card"><span class="tag" style="color:var(--teal)">Seaborn</span><h3>Statistical charts, fast</h3><p>Distributions, relationships and groups in one line, straight from a DataFrame.</p></div>
    <div class="card"><span class="tag" style="color:var(--purple)">Plotly</span><h3>Interactive</h3><p>Hover, zoom and filter, for notebooks, dashboards and sharing in a browser.</p></div>
  </div>
  <pre class="code">import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

sns.histplot(data=orders, x="amount", hue="segment", log_scale=True)   # distribution
plt.title("Order value by segment"); plt.show()

fig = px.line(monthly, x=monthly["month"].astype(str), y="revenue",
              color="segment", title="Monthly revenue")                    # interactive trend
fig.show()</pre>
  <h2>Exploratory data analysis</h2>
  <div class="grid g2">
    <div class="card"><h3>EDA checklist</h3><ol style="margin:0;padding-left:20px"><li>Shape, columns and types: does it match what you were told?</li><li>Missing values and duplicates</li><li>Each column's distribution, and the outliers</li><li>The target or outcome you care about: its balance and its drivers</li><li>Relationships between columns; correlations</li><li>Changes over time; differences between segments</li><li>Write down every finding and every question</li></ol></div>
    <div class="card"><h3>Good EDA</h3><ul style="margin:0;padding-left:18px"><li>Start from questions, and write hypotheses before you look</li><li>Check surprising results against the raw rows</li><li>Correlation is not cause: say what could explain a pattern</li><li>Show a few clear charts with plain titles that state the finding</li><li>End with what to do next: fix the data, collect more, or build a model</li></ul></div>
  </div>
  <h2>Practice projects</h2>
  <div class="grid g3">
    <div class="card"><h3>Sales analysis</h3><p>A public retail or e-commerce dataset: clean it, find the best and worst products and months, and explain the trend in five charts.</p></div>
    <div class="card"><h3>Support tickets</h3><p>Ticket volumes, resolution times and categories: where are the delays? A good warm-up for <a href="#cx-metrics">contact-center metrics</a>.</p></div>
    <div class="card"><h3>Before the model</h3><p>Take a classic ML dataset (house prices, churn, Titanic), do a full EDA and list the features you'd build. Then move to <a href="#ml-basics">ML fundamentals</a>.</p></div>
  </div>
  <div class="callout"><b>Ready for the next stage when you can:</b> load any table into Pandas and clean it in a re-runnable script; summarize and join tables without loops; pick the right chart for a question; and write up an EDA that someone else can follow. Next: <a href="#ml-basics">Machine learning</a>.</div>
  <p class="muted" style="font-size:13px">Go deeper: the <a href="https://numpy.org/doc/stable/user/absolute_beginners.html">NumPy beginner's guide</a>, the <a href="https://pandas.pydata.org/docs/user_guide/index.html">pandas user guide</a>, the <a href="https://seaborn.pydata.org/tutorial.html">seaborn tutorial</a> and the <a href="https://plotly.com/python/">Plotly Python docs</a>.</p>
</section>
'''

before_section('ml-basics', PROG)
before_section('ml-basics', DATA)
nav_before('ml-basics', 'prog-fundamentals', 'blue', 'Programming fundamentals for AI')
nav_before('ml-basics', 'data-analysis', 'green', 'Data analysis for AI')

# Diagrams
DEFS = r"""
DEFS.progpath={vb:[1000,300],title:'Programming fundamentals for AI',nodes:[Q('py',10,115,'Python basics','types · functions · files','blue','Types, control flow, functions, files and errors, in a virtual environment.',150,70),
 Q('oop',175,115,'OOP','classes · dataclasses','purple','Classes for model wrappers, tools and configuration; composition over inheritance.',150,70),
 Q('dsa',340,115,'Data structures','dict · set · heap · Big-O','amber','The structure decides the speed: dict and set lookups, heaps for top-k, graphs for plans.',150,70),
 Q('git',505,20,'Git & GitHub','branch · commit · PR','orange','Every exercise in a repository; branches, pull requests and checks.',150,62),
 Q('sql',505,215,'SQL basics','select · join · group','teal','Get data out of databases: filters, joins, groups and window functions.',150,62),
 Q('proj',690,115,'First project','tested · on GitHub','green','A small program with tests and a README that someone else can run.',150,70),
 Q('next',860,115,'Next stage','math · data analysis','gray','Mathematics for AI, then data analysis with NumPy and Pandas.',130,70)],
 edges:[E('py','oop'),E('oop','dsa'),E('dsa','git'),E('dsa','sql'),E('git','proj'),E('sql','proj'),E('proj','next')],
 steps:[{title:'Python basics',n:['py'],t:'Write small scripts without copying.'},{title:'OOP',e:['py>oop'],t:'Classes and dataclasses; keep hierarchies shallow.'},{title:'Data structures',e:['oop>dsa'],t:'Know what each operation costs.'},{title:'Git & GitHub',e:['dsa>git'],t:'Branches, commits and pull requests from day one.'},{title:'SQL',e:['dsa>sql'],t:'Selects, joins and groups.'},{title:'First project',e:['git>proj','sql>proj'],t:'Tested, documented, on GitHub.'},{title:'Next',e:['proj>next'],t:'Mathematics for AI, then data analysis.'}]};
DEFS.edaflow={vb:[1000,300],title:'From raw data to findings',nodes:[Q('ld',10,115,'Load','CSV · Parquet · SQL','gray','Read the data with explicit types; keep the raw files untouched.',140,70),
 Q('in',165,115,'Inspect','shape · types · missing','blue','Shape, columns, types, missing values and duplicates.',150,70),
 Q('cl',330,115,'Clean','fix · flag · document','amber','Fix types, missing values, duplicates, categories and outliers, in re-runnable code.',150,70),
 Q('tr',495,20,'Transform','NumPy · Pandas','purple','New columns, joins, groups and pivots with vectorized operations.',150,62),
 Q('vz',495,215,'Visualize','Matplotlib · Seaborn · Plotly','teal','The right chart for each question; interactive when sharing.',150,62),
 Q('eda',670,115,'Explore','EDA checklist','green','Distributions, relationships, time and segments; findings and questions.',150,70),
 Q('out',845,115,'Findings','summary · next steps','orange','Five clear findings, the charts that show them, and what to do next.',145,70)],
 edges:[E('ld','in'),E('in','cl'),E('cl','tr'),E('cl','vz'),E('tr','eda'),E('vz','eda'),E('eda','cl',{dash:1,curve:-90,l:'found an issue'}),E('eda','out')],
 steps:[{title:'Load',n:['ld'],t:'Explicit types; raw data untouched.'},{title:'Inspect',e:['ld>in'],t:'Shape, types, missing values, duplicates.'},{title:'Clean',e:['in>cl'],t:'Every step in code, so it can be re-run.'},{title:'Transform',e:['cl>tr'],t:'Vectorized NumPy and Pandas, no row loops.'},{title:'Visualize',e:['cl>vz'],t:'One clear chart per question.'},{title:'Explore',e:['tr>eda','vz>eda'],t:'Work through the EDA checklist.'},{title:'Loop back',e:['eda>cl'],t:'EDA usually finds more cleaning to do.'},{title:'Findings',e:['eda>out'],t:'Say what it shows and what to do next.'}]};
""".strip('\n') + '\n'
rep('DEFS.idp={', DEFS + 'DEFS.idp={')

# Calculators
CALC = r"""
/* Big-O and DataFrame memory calculators */
(function(){const g=id=>document.getElementById(id);if(!g('boOut'))return;
 const F={'1':n=>1,log:n=>Math.log2(Math.max(2,n)),n:n=>n,nlogn:n=>n*Math.log2(Math.max(2,n)),n2:n=>n*n,n3:n=>n*n*n};
 const big=x=>x>=1e12?(x/1e12).toFixed(1)+' trillion':x>=1e9?(x/1e9).toFixed(1)+' billion':x>=1e6?(x/1e6).toFixed(1)+' million':Math.round(x).toLocaleString('en-US');
 const dur=t=>t<1e-3?(t*1e6).toFixed(1)+' µs':t<1?(t*1e3).toFixed(1)+' ms':t<120?t.toFixed(1)+' s':t<7200?(t/60).toFixed(1)+' min':t<172800?(t/3600).toFixed(1)+' h':t<63072000?(t/86400).toFixed(1)+' days':(t/31536000).toFixed(0)+' years';
 function r(){const n=Math.max(1,+g('boN').value||1),ops=F[g('boC').value](n),sp=+g('boS').value,t=ops/sp;
  g('boOut').innerHTML=`<p style="margin:4px 0 0">About <b>${big(ops)}</b> steps: <b>${dur(t)}</b>.${t>60&&g('boC').value.startsWith('n')&&g('boC').value!=='n'&&g('boC').value!=='nlogn'?' <b style="color:var(--pink)">Too slow: look for a dict, set, sort or vectorized alternative.</b>':''}</p>`;}
 ['boN'].forEach(id=>{g(id).oninput=r;g(id).onchange=r;});['boC','boS'].forEach(id=>g(id).onchange=r);r();})();
(function(){const g=id=>document.getElementById(id);if(!g('dmOut'))return;
 const mb=b=>b>=1e9?(b/1e9).toFixed(2)+' GB':(b/1e6).toFixed(1)+' MB';
 function r(){const R=Math.max(1,+g('dmR').value||1),N=Math.max(0,+g('dmN').value||0),B=+g('dmB').value,S=Math.max(0,+g('dmS').value||0),L=Math.max(1,+g('dmL').value||1),U=Math.max(1,+g('dmU').value||1);
  const num=R*N*B,obj=R*S*(8+49+L),code=U<=127?1:U<=32767?2:4,cat=S*(R*code+U*(49+L)),arw=R*S*(L+4),mx=Math.max(num+obj,1);
  const row=(l,v,c)=>`<div class="memrow" style="grid-template-columns:minmax(150px,250px) 1fr 90px"><span>${l}</span><div class="membar" style="width:${Math.max(.5,v/mx*100)}%;background:var(--${c})"></div><b class="mono">${mb(v)}</b></div>`;
  g('dmOut').innerHTML=row('Numbers',num,'blue')+row('Text as Python strings',obj,'pink')+row('Text as categories',cat,'green')+row('Text as Arrow strings',arw,'teal')+
   `<p style="margin:8px 0 0">Total with plain strings: <b>${mb(num+obj)}</b>; with categories: <b>${mb(num+cat)}</b>. ${U<R/2?'Repeated text values: the category type saves the most.':'Mostly unique text: Arrow strings save more than categories.'}</p>`;}
 ['dmR','dmN','dmS','dmL','dmU'].forEach(id=>{g(id).oninput=r;g(id).onchange=r;});g('dmB').onchange=r;r();})();
"""
rep('/* governance calc */', CALC.strip('\n') + '\n/* governance calc */')
rep('#hyperscaler-calc select,#claude-architect select{width:auto;max-width:100%}',
    '#hyperscaler-calc select,#claude-architect select,#prog-fundamentals select,#data-analysis select{width:auto;max-width:100%}')

# Roadmap: link stages 1 and 3 to their pages
rep("['Programming fundamentals',[2,4],'Python basics, OOP, data structures & algorithms, Git & GitHub, SQL basics','']",
    "['Programming fundamentals',[2,4],'Python basics, OOP, data structures & algorithms, Git & GitHub, SQL basics','prog-fundamentals']")
rep("['Data analysis',[2,4],'NumPy, Pandas, data cleaning, visualization (Matplotlib, Seaborn, Plotly), EDA','']",
    "['Data analysis',[2,4],'NumPy, Pandas, data cleaning, visualization (Matplotlib, Seaborn, Plotly), EDA','data-analysis']")

# All calculators page
rep('<b>143 calculators</b>: <b>24 calculator tools</b> for planning, budgeting and sizing, and <b>119 quick formula calculators</b> on 51 pages',
    '<b>145 calculators</b>: <b>24 calculator tools</b> for planning, budgeting and sizing, and <b>121 quick formula calculators</b> on 53 pages')
i = s.index('<section id="calculators"')
j = s.index('<tr><td>RAG &amp; knowledge</td>', i)
s = s[:j] + ('<tr><td>Models &amp; ML</td><td><a href="#prog-fundamentals">Programming fundamentals for AI</a></td><td>1</td><td>How long will it take? (Big-O)</td></tr>\n'
             '    <tr><td>Models &amp; ML</td><td><a href="#data-analysis">Data analysis for AI</a></td><td>1</td><td>How much memory will it take? (DataFrame)</td></tr>\n    ') + s[j:]

# Glossary
NEW_TERMS = r"""['Big-O notation','found',1,'How the work an algorithm does grows with the size of its input, such as O(n) for one pass or O(n²) for a loop inside a loop.','d','prog-fundamentals'],
['Window function (SQL)','found',2,'A SQL calculation over related rows that keeps every row, such as a running total, a rank or the previous value.','d','prog-fundamentals'],
['Vectorization','found',1,'Running an operation on a whole array at once in compiled code instead of looping in Python; the core idea behind NumPy and Pandas.','d','data-analysis'],
['Exploratory data analysis (EDA)','found',1,'Looking at a dataset systematically (types, missing values, distributions, relationships) before modelling, to find problems and patterns.','d','data-analysis'],
"""
i = s.index('const AC=[')
j = s.index('\n];', i)
s = s[:j] + '\n' + NEW_TERMS.rstrip('\n').rstrip(',') + ',' + s[j:]

# References, review and changelog
rep(" dun:['Dunlosky et al.", " pytut:['The Python tutorial','https://docs.python.org/3/tutorial/'],progit:['Pro Git book','https://git-scm.com/book/en/v2'],pgtut:['PostgreSQL tutorial','https://www.postgresql.org/docs/current/tutorial.html'],npy:['NumPy: the absolute basics for beginners','https://numpy.org/doc/stable/user/absolute_beginners.html'],pdug:['pandas user guide','https://pandas.pydata.org/docs/user_guide/index.html'],\n dun:['Dunlosky et al.")
rep("'claude-architect':['bea','mcp','cc'],", "'claude-architect':['bea','mcp','cc'],'prog-fundamentals':['pytut','progit','pgtut'],'data-analysis':['npy','pdug'],")
rep("const CHANGES=[", "const CHANGES=[{v:'30',d:'2026-12-04',t:'Roadmap stages: programming fundamentals and data analysis',items:['New page: programming fundamentals for AI (Python, OOP, data structures and algorithms, Git and GitHub, SQL), with a week-by-week plan, code, a complexity calculator and practice projects','New page: data analysis for AI (NumPy, Pandas, cleaning, Matplotlib, Seaborn and Plotly, EDA), with a week-by-week plan, code, a DataFrame memory calculator and practice projects','The AI engineer roadmap links both stages to their pages; 4 new AI Acumen terms']},")

SRC.write_text(s, encoding='utf-8')
print('applied: 2 pages, 2 calculators, 4 terms')
