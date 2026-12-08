PAGES = {}

def cell(b, c, j):
    return f'<span data-when="lang:benchdog">{b}</span><span data-when="lang:cel">{c}</span><span data-when="lang:jdm">{j}</span>'

ROWS = [
    ("1", cell("&gt;= 50", "headcount &gt;= 50", "&gt;= 50"), cell('"enterprise"', 'client.tier == "enterprise"', '"enterprise"'), cell("&lt; 48", "lead_hours &lt; 48", "&lt; 48"), "Needs approval", "ops-lead"),
    ("2", cell("&gt;= 50", "headcount &gt;= 50", "&gt;= 50"), cell("-", "true", "-"), cell("&gt;= 48", "lead_hours &gt;= 48", "&gt;= 48"), "Two restaurants", "-"),
    ("3", cell("[10..49]", "headcount in range(10, 49)", "[10..49]"), cell("-", "true", "-"), cell("&gt;= 24", "lead_hours &gt;= 24", "&gt;= 24"), "One restaurant", "-"),
    ("4", cell("[40..60]", "headcount in range(40, 60)", "[40..60]"), cell('"startup"', 'client.tier == "startup"', '"startup"'), cell("-", "true", "-"), "One restaurant", "-"),
    ("5", cell("&lt; 10", "headcount &lt; 10", "&lt; 10"), cell("-", "true", "-"), cell("-", "true", "-"), "Individual boxes", "-"),
]

def rows(hit=None, clash=()):
    out = []
    for r in ROWS:
        cls = "hit" if r[0] == hit else ("clash" if r[0] in clash else "")
        out.append(f'<tr class="{cls}"><td>{r[0]}</td><td class="t-mono">{r[1]}</td><td class="t-mono">{r[2]}</td><td class="t-mono">{r[3]}</td><td>{r[4]}</td><td class="t-mono">{r[5]}</td></tr>')
    return "".join(out)

TABLE_HEAD = '<thead><tr><th>#</th><th>headcount</th><th>client.tier</th><th>lead_hours</th><th>→ service</th><th>→ approver</th></tr></thead>'

PAGES["tables"] = dict(
    title="Truss: decision table",
    nav="#/tables",
    start="lang:benchdog kind:constraint test:none lint:none",
    banner=("Decision table, on a Lattice grid", "A rules author edits rules as rows, in the expression language of their choice. Run a test row, or let the solver look for gaps and overlaps.",
            [("lint:clash", "Overlap found"), ("kind:eca", "Reactive rule")]),
    html=f"""
<div class="t-head"><div><div class="t-crumb">Decision tables / orders</div><h1>Order service rules</h1><p class="t-sub">One row is one rule. A constraint row goes into the solve. A reactive row runs when its event or schedule fires. The hit policy follows DMN.</p></div>
<div class="t-actions"><div class="t-seg" role="group" aria-label="Rule kind"><button data-set="kind:constraint">Constraint</button><button data-set="kind:eca">Reactive</button></div><div class="t-seg" role="group" aria-label="Expression language"><button data-set="lang:benchdog">Benchdog</button><button data-set="lang:cel">CEL</button><button data-set="lang:jdm">JDM</button></div></div></div>
<div class="t-cols"><div>
<section class="t-card" data-when="kind:constraint"><div class="t-hd"><h2>Rules <span class="t-chip">hit policy: Unique</span></h2><div class="t-actions"><button class="t-btn small" data-set="lint:clash">Check gaps and overlaps</button><button class="t-btn small" data-toast="Row 6 added">Add row</button></div></div>
<div data-when="test:none"><div data-when="lint:none"><table class="t-table">{TABLE_HEAD}<tbody>{rows()}</tbody></table></div><div data-when="lint:clash"><table class="t-table">{TABLE_HEAD}<tbody>{rows(clash=("3","4"))}</tbody></table>
<div class="t-callout bad"><b>Rows 3 and 4 overlap.</b>The solver found an input that matches both rows, and the hit policy Unique permits one match only. <span class="t-mono">headcount = 40, client.tier = "startup", lead_hours = 30</span><div class="t-actions" style="margin-top:.4rem"><button class="t-btn small" data-set="lint:none" data-toast="Hit policy is now First">Change to First</button><button class="t-btn small" data-set="lint:none" data-toast="Row 4 now starts at 50">Narrow row 4</button></div></div>
<div class="t-callout warn"><b>One gap.</b>No row matches <span class="t-mono">headcount = 55, lead_hours = 12</span> for a client that is not enterprise.</div></div></div>
<div data-when="test:run"><table class="t-table">{TABLE_HEAD}<tbody>{rows(hit="2")}</tbody></table></div>
</section>
<section class="t-card" data-when="kind:eca"><div class="t-hd"><h2>Reactive rule: large order alert</h2><span class="t-chip ok">active</span></div>
<dl class="t-kv"><dt>When</dt><dd><span class="t-chip">event</span> <span class="t-mono">order.created</span>, <span class="t-mono">order.updated</span> &nbsp; <span class="t-chip">schedule</span> <span class="t-mono">0 6 * * 1</span></dd><dt>Records</dt><dd>Order, scope <span class="t-mono">upcoming</span></dd><dt>If</dt><dd class="t-mono">{cell('headcount &gt;= 50 and lead_hours &lt; 48', 'order.headcount &gt;= 50 &amp;&amp; order.lead_hours &lt; 48', 'headcount &gt;= 50 and lead_hours &lt; 48')}</dd><dt>Then</dt><dd><span class="t-mono">notify.slack</span>(#ops, template "large-order") · <span class="t-mono">order.flag</span>("needs-approval")</dd><dt>Runs</dt><dd>Once for each record · last run 08:15, 3 fired</dd></dl>
<div class="t-pad t-actions"><a class="t-btn small" href="runs.html">See the runs</a><button class="t-btn small" data-toast="Dry run: 3 orders match, no action sent">Dry run</button></div></section>
</div><div>
<section class="t-card"><div class="t-hd"><h2>Test a row</h2></div><div class="t-pad"><label class="t-small t-muted">Input (JSON)</label><pre class="t-code" style="margin:.3rem 0 .6rem">{{ "headcount": 64,
  "client": {{ "tier": "growth" }},
  "lead_hours": 72 }}</pre><button class="t-btn primary" data-set="test:run">Run test</button> <button class="t-btn" data-set="test:none">Clear</button></div>
<div data-when="test:run" class="t-callout ok"><b>Row 2 matches.</b>service = Two restaurants · approver = none · 0.2 ms</div></section>
<section class="t-card"><h2>Used by</h2><table class="t-table"><tbody><tr><td><a href="models.html">Weekly catering plan</a></td><td><span class="t-chip">constraint</span></td></tr><tr><td><a href="configurator.html">Order configurator</a></td><td><span class="t-chip">constraint</span></td></tr><tr><td>Large order alert</td><td><span class="t-chip">reactive</span></td></tr></tbody></table></section>
</div></div>
""")

def node(x, y, w, name, variant, cls="", key="", vcls="v", meta=""):
    sel = f' data-set="node:{key}"' if key else ""
    return f'<g class="node {cls}" transform="translate({x},{y})"{sel} tabindex="0" role="button" aria-label="{name}"><rect width="{w}" height="58" rx="8"/><text x="12" y="22" font-weight="600">{name}</text><text class="{vcls}" x="12" y="40">{variant}</text><text class="m" x="{w-12}" y="22" text-anchor="end">{meta}</text></g>'

def graph(state):
    bad = state == "tight"
    up_v = "esrgan-x2 · 1.6 GB" if bad else "esrgan-x2"
    enc_cls = "bad" if bad else ""
    enc_v = "av1-gpu ✕ 0.8 GB" if bad else "av1-gpu"
    edge = "eb" if bad else "e"
    return f"""<svg class="t-graph" viewBox="0 0 860 300" role="img" aria-label="Pipeline graph">
<path class="e" d="M150 80 C175 80 175 80 200 80"/><path class="e" d="M350 80 C380 80 380 60 410 60"/><path class="e" d="M350 80 C380 80 380 170 410 170"/>
<path class="e" d="M560 60 C590 60 590 120 620 120"/><path class="{edge}" d="M560 170 C590 170 590 120 620 120"/><path class="e" d="M730 150 C730 200 730 210 730 222"/>
{node(10,51,140,"Ingest","s3-batch","", "", "v","CPU")}
{node(200,51,150,"Decode","ffmpeg-cpu","", "", "v","CPU")}
{node(410,31,150,"Thumbnail","webp-q80","", "", "v","CPU")}
{node(410,141,150,"Upscale",up_v,"sel","upscale","vb" if bad else "v","GPU")}
{node(620,91,160,"Encode",enc_v,enc_cls,"encode","vb" if bad else "v","GPU")}
{node(660,222,140,"Publish","cdn-push","", "", "v","NET")}
</svg>"""

PAGES["pipelines"] = dict(
    title="Truss: pipeline editor",
    nav="#/pipelines",
    start="budget:normal node:upscale",
    banner=("Pipeline editor, on a Spline graph", "A builder draws the steps, and the solver picks one variant for each step inside the budgets. Make the GPU budget tight to see the conflict on the graph.",
            [("budget:tight", "Tight GPU budget")]),
    html=f"""
<div class="t-head"><div><div class="t-crumb">Pipelines / media</div><h1>Video upload pipeline</h1><p class="t-sub">Each step has variants with a cost, a time, a quality and a resource need. Truss picks the variants that give the best quality inside the budgets. The render is the demo: the same model fits ETL, CI and AI steps.</p></div>
<div class="t-actions"><div class="t-seg" role="group" aria-label="GPU budget"><button data-set="budget:normal">GPU 4 GB</button><button data-set="budget:tight">GPU 2 GB</button></div><button class="t-btn primary" data-toast="Solved in 38 ms in the WASM worker">Solve</button></div></div>
<div class="t-cols"><div>
<section class="t-card"><div class="t-hd"><h2>Graph</h2><span class="t-small t-muted">Drag a step. Click a step to see its variants.</span></div>
<div data-when="budget:normal">{graph("normal")}</div><div data-when="budget:tight">{graph("tight")}</div>
<div data-when="budget:tight" class="t-callout bad"><b>No variant of Encode fits.</b>Upscale <span class="t-mono">esrgan-x2</span> is the minimum for the quality floor of 0.8, and it takes 1.6 GB. Encode <span class="t-mono">av1-gpu</span> needs 0.8 GB. The budget is 2 GB.<div class="t-actions" style="margin-top:.4rem"><button class="t-btn small" data-set="budget:normal" data-toast="Quality floor is now 0.7: Encode uses av1-gpu">Lower the quality floor to 0.7</button><button class="t-btn small" data-toast="Encode now permits h264-cpu, at a cost of 0.4 s">Permit a CPU encode</button></div></div>
</section>
<section class="t-card"><h2>Budgets</h2>
<div class="t-budget"><span>Time per item</span><div class="t-meter"><i style="width:72%"></i></div><span class="t-mono">0.86 / 1.2 s</span></div>
<div class="t-budget"><span>Cost per item</span><div class="t-meter"><i style="width:55%"></i></div><span class="t-mono">$0.0022</span></div>
<div class="t-budget"><span>GPU memory</span><div class="t-meter"><i data-when="budget:normal" style="width:60%"></i><i data-when="budget:tight" class="bad" style="width:100%"></i></div><span class="t-mono"><span data-when="budget:normal">2.4 / 4 GB</span><span data-when="budget:tight">2.4 / 2 GB</span></span></div>
<div class="t-budget"><span>Quality (min)</span><div class="t-meter"><i class="warn" style="width:84%"></i></div><span class="t-mono">0.84 ≥ 0.8</span></div>
</section></div>
<div><section class="t-card"><div class="t-hd"><h2><span data-when="node:upscale">Step: Upscale</span><span data-when="node:encode">Step: Encode</span></h2><span class="t-chip">Formwright form</span></div>
<div data-when="node:upscale"><table class="t-table"><thead><tr><th>Variant</th><th class="n">Time</th><th class="n">GPU</th><th class="n">Quality</th></tr></thead><tbody>
<tr><td class="t-mono">none</td><td class="n">0 s</td><td class="n">0</td><td class="n">0.60</td></tr><tr><td class="t-mono">bicubic</td><td class="n">0.05 s</td><td class="n">0</td><td class="n">0.70</td></tr>
<tr class="hit"><td class="t-mono">esrgan-x2 ✓</td><td class="n">0.31 s</td><td class="n">1.6 GB</td><td class="n">0.86</td></tr><tr><td class="t-mono">esrgan-x4</td><td class="n">0.74 s</td><td class="n">2.5 GB</td><td class="n">0.93</td></tr></tbody></table>
<dl class="t-kv"><dt>Needs</dt><dd>capability <span class="t-mono">gpu.cuda</span></dd><dt>Rule</dt><dd class="t-mono">if input.height &lt; 720 then variant != "none"</dd></dl></div>
<div data-when="node:encode"><table class="t-table"><thead><tr><th>Variant</th><th class="n">Time</th><th class="n">GPU</th><th class="n">Size</th></tr></thead><tbody><tr><td class="t-mono">h264-cpu</td><td class="n">0.42 s</td><td class="n">0</td><td class="n">1.00</td></tr><tr class="hit"><td class="t-mono">av1-gpu ✓</td><td class="n">0.12 s</td><td class="n">0.8 GB</td><td class="n">0.62</td></tr></tbody></table></div>
<div class="t-pad t-actions"><button class="t-btn small" data-set="node:upscale">Upscale</button><button class="t-btn small" data-set="node:encode">Encode</button></div></section>
<section class="t-card"><h2>Objective</h2><dl class="t-kv"><dt>1</dt><dd>max quality</dd><dt>2</dt><dd>min cost per item</dd><dt>3</dt><dd>min time per item</dd></dl></section></div></div>
""")
