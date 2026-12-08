PAGES = {}

PAGES["configurator"] = dict(
    title="Truss: configurator with why-not",
    nav="#/configurator",
    start="diet:none style:buffet",
    banner=("Configurator, on a Formwright form", "A customer builds an order. After each choice the solver disables the options that cannot work. Pick Kosher, then ask why Buffet is off.",
            [("diet:kosher style:boxes", "Kosher picked")]),
    html="""
<div class="t-head"><div><div class="t-crumb">Configurator / preview</div><h1>Order configurator</h1><p class="t-sub">This is how a host app shows a Truss model to a customer: a Formwright form in configurator mode. Each change runs a propagation solve in the WASM worker, in about 40 ms.</p></div><div class="t-actions"><span class="t-chip accent">model: order-options v5</span></div></div>
<div class="t-cols"><div><section class="t-card"><div class="t-pad">
<div class="t-field"><b>Dietary needs</b><div class="t-opts">
<button class="t-opt" data-set="diet:none">None<small>All restaurants</small></button>
<button class="t-opt" data-set="diet:vegan">Vegan<small>14 restaurants</small></button>
<button class="t-opt" data-set="diet:kosher">Kosher<small>3 restaurants</small></button>
<button class="t-opt" data-set="diet:halal">Halal<small>6 restaurants</small></button></div></div>
<div class="t-field"><b>Service style</b>
<div class="t-opts" data-when="diet:none|vegan|halal">
<button class="t-opt" data-set="style:buffet">Buffet<small>From 15 people</small></button>
<button class="t-opt" data-set="style:family">Family style<small>From 10 people</small></button>
<button class="t-opt" data-set="style:boxes">Individual boxes<small>Any size</small></button></div>
<div class="t-opts" data-when="diet:kosher">
<span class="t-opt blocked" aria-disabled="true">Buffet<small>Not possible · <button class="t-why" data-open="#why-buffet">Why not?</button></small></span>
<span class="t-opt blocked" aria-disabled="true">Family style<small>Not possible · <button class="t-why" data-open="#why-buffet">Why not?</button></small></span>
<button class="t-opt" data-set="style:boxes" aria-pressed="true">Individual boxes<small>Any size</small></button></div></div>
<div class="t-field"><b>People</b><input class="t-input" style="max-width:8rem" value="64" aria-label="People"></div>
<div class="t-field"><b>Delivery</b><div class="t-opts"><button class="t-opt" aria-pressed="true">Tue 12:00<small>Lead time 72 h</small></button><button class="t-opt">Mon 12:00<small>Lead time 48 h</small></button></div></div>
</div></section></div>
<div><section class="t-card"><h2>What the solver says</h2>
<div data-when="diet:none|vegan|halal" class="t-callout ok"><b>All styles are open.</b>212 valid combinations remain.</div>
<div data-when="diet:kosher" class="t-callout warn"><b>2 options closed.</b>Kosher leaves 3 restaurants, and none of them serves a buffet or family style. 9 valid combinations remain.</div>
<dl class="t-kv"><dt>Solve</dt><dd>propagation only, 38 ms</dd><dt>Runtime</dt><dd>cp-sat WASM, 1 thread</dd><dt>Rules</dt><dd><a href="tables.html">Order service rules</a> · Restaurant facts</dd></dl></section></div></div>
<dialog class="t-dialog" id="why-buffet"><div class="t-pad"><b>Why Buffet is not possible</b><p class="t-small">These rules block it with your other choices. Change one of your choices to open it.</p>
<ol class="t-small" style="padding-left:1.1rem"><li><b>Dietary: Kosher</b> (your choice) keeps 3 restaurants.</li><li><b>Restaurant facts</b>: none of the 3 lists <span class="t-mono">buffet</span> or <span class="t-mono">family</span> in <span class="t-mono">service_styles</span>.</li><li><b>Order service rules, row 2</b>: 64 people with 72 h lead time needs two restaurants of the same style.</li></ol></div>
<div class="ui-actions"><button class="t-btn" data-close>Close</button><button class="t-btn primary" data-close data-set="diet:none" data-toast="Dietary need cleared: Buffet is open">Clear Kosher</button></div></dialog>
""")

RUN_ROWS = [
    ("08:15:02", "Large order alert", "event order.created", "Order 4471", "fired", "ok", "41 ms", "r1"),
    ("08:15:02", "Large order alert", "event order.created", "Order 4472", "skipped", "", "3 ms", "r2"),
    ("06:00:00", "Monday restaurant check", "schedule 0 6 * * 1", "62 records", "fired", "ok", "1.9 s", "r3"),
    ("05:44:17", "Sync approver", "event order.updated", "Order 4398", "failed", "bad", "5.0 s", "r4"),
]

def run_table():
    out = []
    for t, rule, trig, rec, outc, c, d, k in RUN_ROWS:
        out.append(f'<tr><td class="t-mono">{t}</td><td><button class="t-why" data-set="run:{k}">{rule}</button></td><td class="t-mono t-small">{trig}</td><td>{rec}</td><td><span class="t-chip {c}">{outc}</span></td><td class="n">{d}</td></tr>')
    return "".join(out)

PAGES["runs"] = dict(
    title="Truss: rule runs",
    nav="#/runs",
    start="run:r1",
    banner=("Rule runs, in the Benchdog log layout", "An operator reads each run of a reactive rule: the trigger, each fact of the predicate, and the action. Open the failed run.",
            [("run:r4", "Failed run")]),
    html=f"""
<div class="t-head"><div><div class="t-crumb">Run / rule runs</div><h1>Rule runs</h1><p class="t-sub">Each time an event or a schedule fires a reactive rule, Truss writes one run: what it read, what each fact gave, and what the action did.</p></div>
<div class="t-actions"><input class="t-input" style="width:16rem" value="rule:* outcome:*" aria-label="Filter the runs"><div class="t-seg" role="group" aria-label="Range"><button>1 h</button><button aria-pressed="true">24 h</button><button>7 d</button></div></div></div>
<div class="t-cols"><section class="t-card"><table class="t-table"><thead><tr><th>Time</th><th>Rule</th><th>Trigger</th><th>Record</th><th>Outcome</th><th class="n">Time</th></tr></thead><tbody>{run_table()}</tbody></table></section>
<div><section class="t-card" data-when="run:r1"><div class="t-hd"><h2>Order 4471 · fired</h2><span class="t-chip ok">ok</span></div>
<ul class="t-eval"><li><span class="y">✓ and</span><ul><li><span class="y">✓</span> headcount &gt;= 50 <span class="t-muted">· 64</span></li><li><span class="y">✓</span> lead_hours &lt; 48 <span class="t-muted">· 30</span></li><li><span class="y">✓ not</span> <ul><li><span class="no">✗</span> client.tier == "enterprise" <span class="t-muted">· "growth"</span></li></ul></li></ul></li></ul>
<dl class="t-kv"><dt>Action 1</dt><dd><span class="t-mono">notify.slack</span> · sent, 212 ms</dd><dt>Action 2</dt><dd><span class="t-mono">order.flag</span> · "needs-approval"</dd><dt>Once</dt><dd>This record will not fire this rule again.</dd></dl></section>
<section class="t-card" data-when="run:r2"><div class="t-hd"><h2>Order 4472 · skipped</h2><span class="t-chip">skipped</span></div><ul class="t-eval"><li><span class="no">✗ and</span><ul><li><span class="no">✗</span> headcount &gt;= 50 <span class="t-muted">· 18</span></li><li class="t-muted">lead_hours &lt; 48 · not read</li></ul></li></ul></section>
<section class="t-card" data-when="run:r3"><div class="t-hd"><h2>Monday restaurant check · fired</h2><span class="t-chip ok">ok</span></div><dl class="t-kv"><dt>Records</dt><dd>62 restaurants, 4 matched</dd><dt>Action</dt><dd><span class="t-mono">solve</span>(Weekly catering plan) · optimal, 4.8 s</dd></dl></section>
<section class="t-card" data-when="run:r4"><div class="t-hd"><h2>Order 4398 · failed</h2><span class="t-chip bad">failed</span></div>
<div class="t-callout bad"><b>The action timed out.</b><span class="t-mono">crm.update_approver</span> got no answer in 5 s. Truss retries 2 more times, with backoff.</div>
<dl class="t-kv"><dt>Retry</dt><dd>09:44 (1 of 2)</dd><dt>Trace</dt><dd><a href="#">Open in Benchdog</a></dd></dl><div class="t-pad"><button class="t-btn small" data-toast="Run queued again">Run again</button></div></section></div></div>
""")

PAGES["agent"] = dict(
    title="Truss: agent change request",
    nav="#/agent",
    start="cr:open",
    banner=("Agent change request, in the Kiln review layout", "A planner asks for a rule in plain words. The agent writes a spec change, Truss solves the recorded plans again, and a person approves it.",
            [("cr:approved", "Approved")]),
    html="""
<div class="t-head"><div><div class="t-crumb">Change requests / #14</div><h1>Limit each restaurant to two meals a week for each client</h1><p class="t-sub">Written by the Foreman agent from one sentence. Nothing changes until a person approves the request.</p></div>
<div class="t-actions"><span data-when="cr:open" class="t-chip warn">open</span><span data-when="cr:approved" class="t-chip ok">approved, live in spec v4</span></div></div>
<div class="t-cols3" style="grid-template-columns:18rem minmax(0,1fr) 18rem">
<div style="border-right:1px solid var(--border)"><div class="t-pane-h">Conversation</div><div class="t-chat">
<div class="t-msg me">No client should get the same restaurant more than twice in a week.</div>
<div class="t-msg">I added the group <b>repeat-limit</b> at priority 3, above cuisine variety. I also solved the 12 recorded weeks again.</div>
<div class="t-msg me">Should it be hard?</div>
<div class="t-msg">No. A hard rule makes week 49 of one client infeasible. At priority 3 Truss can relax it.</div>
<input class="t-input" value="" placeholder="Ask for a change" aria-label="Ask for a change"></div></div>
<div style="border-right:1px solid var(--border)"><div class="t-pane-h"><span>models/catering.truss.ts</span><span class="t-chip">+9 −1</span></div>
<pre class="t-code">  m.group('capacity', { priority: 2 }, capacityRules(assign))
<span class="del">- m.group('variety', { priority: 3 }, varietyRules(assign))</span><span class="add">+ m.group('repeat-limit', { priority: 3 },</span><span class="add">+   clients.flatMap((client) =&gt;</span><span class="add">+     restaurants.map((r) =&gt;</span><span class="add">+       m.sum(assign.where({ client, restaurant: r })).lte(2),</span><span class="add">+     ),</span><span class="add">+   ),</span><span class="add">+ )</span><span class="add">+ m.group('variety', { priority: 4 }, varietyRules(assign))</span><span class="add">+ // shortcut: weekly window only, upgrade to a rolling window if asked</span>
  m.stages([maximize(favourites), maximize(favCuisines), …])</pre></div>
<div><div class="t-pane-h">Impact</div>
<table class="t-table"><tbody><tr><td>Recorded weeks</td><td class="n">12</td></tr><tr><td><span class="t-chip ok">same plan</span></td><td class="n">7</td></tr><tr><td><span class="t-chip accent">new plan</span></td><td class="n">4</td></tr><tr><td><span class="t-chip warn">relaxed</span></td><td class="n">1</td></tr></tbody></table>
<div class="t-callout warn"><b>Week 49, client 7</b>Only 2 restaurants serve its region. Truss relaxes repeat-limit there.</div>
<div class="t-callout ok"><b>Conformance</b>TS and Ruby give the same 12 plans.</div>
<div class="t-pad t-actions" data-when="cr:open"><button class="t-btn primary" data-set="cr:approved" data-toast="Spec v4 is live">Approve</button><button class="t-btn" data-toast="Comment sent to the agent">Request change</button></div></div>
</div>
""")

PAGES["models-kiln"] = dict(
    title="Truss: model builder, three panes",
    nav="#/models",
    start="view:visual sel:capacity",
    banner=("Model builder, in the Kiln three-pane layout", "A developer moves between the visual model and its TypeScript. The tree, the canvas and the inspector stay in step, and a solve console runs at the bottom.",
            [("view:code", "Code view")]),
    html="""
<div class="t-head"><div><div class="t-crumb">Models / catering</div><h1>Weekly catering plan</h1></div><div class="t-actions"><div class="t-seg" role="group" aria-label="View"><button data-set="view:visual">Visual</button><button data-set="view:code">TypeScript</button></div><button class="t-btn primary" data-toast="Optimal in 4.8 s">Solve</button></div></div>
<div class="t-cols3">
<div style="border-right:1px solid var(--border)"><ul class="t-tree">
<li class="h">Variables</li><li>assign · bool</li><li>daily_meals · int</li><li>cuisine_use · int</li>
<li class="h">Rule groups</li><li><button class="t-why" data-set="sel:one">1 One restaurant for each meal</button></li><li><button class="t-why" data-set="sel:capacity">2 Daily capacity</button></li><li><button class="t-why" data-set="sel:variety">3 Cuisine variety</button></li>
<li class="h">Objectives</li><li>5 stages</li><li class="h">Fixtures</li><li>12 recorded weeks</li></ul></div>
<div style="border-right:1px solid var(--border)">
<div data-when="view:visual"><div class="t-pane-h">Constraint graph</div>
<svg class="t-graph" viewBox="0 0 520 300" role="img" aria-label="Constraint graph"><path class="e" d="M120 70 L260 150"/><path class="e" d="M120 230 L260 150"/><path class="e" d="M400 70 L260 150"/><path class="e" d="M400 230 L260 150"/>
<g class="node" transform="translate(20,45)" data-set="sel:one" role="button" tabindex="0"><rect width="150" height="50" rx="8"/><text x="12" y="22" font-weight="600">one-per-meal</text><text class="m" x="12" y="38">140 rows · hard</text></g>
<g class="node sel" transform="translate(20,205)" data-set="sel:capacity" role="button" tabindex="0"><rect width="150" height="50" rx="8"/><text x="12" y="22" font-weight="600">capacity</text><text class="m" x="12" y="38">108 rows · p2</text></g>
<g class="node" transform="translate(190,125)"><rect width="140" height="50" rx="25"/><text x="70" y="22" text-anchor="middle" font-weight="600">assign</text><text class="m" x="70" y="38" text-anchor="middle">5,040 bools</text></g>
<g class="node" transform="translate(350,45)" data-set="sel:variety" role="button" tabindex="0"><rect width="150" height="50" rx="8"/><text x="12" y="22" font-weight="600">variety</text><text class="m" x="12" y="38">96 rows · p3</text></g>
<g class="node" transform="translate(350,205)"><rect width="150" height="50" rx="8"/><text x="12" y="22" font-weight="600">objective</text><text class="m" x="12" y="38">5 stages</text></g></svg></div>
<div data-when="view:code"><div class="t-pane-h">models/catering.truss.ts</div><pre class="t-code">m.group('capacity', { priority: 2 }, restaurants.flatMap((r) =&gt;
  days.map((day) =&gt;
    m.sum(assign.where({ restaurant: r, day })).lte(r.dailyCapacity),
  ),
))</pre></div>
<div class="t-pane-h" style="border-top:1px solid var(--border)">Solve console</div><pre class="t-code" style="background:none">09:42:01  compile  spec v3 → CpModelProto  5,244 vars
09:42:01  solve    stage 1/5  favourites   optimal  0.6 s
09:42:03  solve    stage 3/5  cost         optimal  1.1 s
09:42:06  done     optimal    4.8 s        WASM 1 thread</pre></div>
<div><div class="t-pane-h">Inspector</div>
<div data-when="sel:capacity"><dl class="t-kv"><dt>Group</dt><dd>capacity</dd><dt>Priority</dt><dd>2</dd><dt>Language</dt><dd>CEL</dd><dt>Rows</dt><dd>108</dd><dt>Relax</dt><dd>allowed</dd><dt>Last solve</dt><dd>tight on 4 days</dd></dl></div>
<div data-when="sel:one"><dl class="t-kv"><dt>Group</dt><dd>one-per-meal</dd><dt>Priority</dt><dd>1 · hard</dd><dt>Rows</dt><dd>140</dd><dt>Relax</dt><dd>never</dd></dl></div>
<div data-when="sel:variety"><dl class="t-kv"><dt>Group</dt><dd>variety</dd><dt>Priority</dt><dd>3</dd><dt>Language</dt><dd>Benchdog</dd><dt>Rows</dt><dd>96</dd><dt>Relax</dt><dd>first</dd></dl></div>
</div></div>
""")

PAGES["models-doc"] = dict(
    title="Truss: model builder, as a document",
    nav="#/models",
    start="sel:none",
    banner=("Model builder, in the Lumberyard document layout", "A business owner reads the model as plain sentences, with the rules as live chips and comments in the margin. Click a rule to see its comment thread.",
            [("sel:capacity", "Comment open")]),
    html="""
<div class="t-docwrap"><article class="t-doc">
<div class="t-crumb">Models / catering · spec v3 · 3 people edit this page</div>
<h1 style="font-size:1.5rem;margin:.2rem 0 1rem">Weekly catering plan</h1>
<p>Each week Truss picks a restaurant for each meal of each client. These are the rules, from the most important to the least important.</p>
<h2>Rules</h2>
<p class="t-rulep">1. Each meal gets exactly <span class="t-ref">one restaurant</span>. <span class="t-chip">hard</span></p>
<p class="t-rulep cmt" data-set="sel:capacity" role="button" tabindex="0">2. A restaurant never gets more meals than its <span class="t-ref">daily capacity</span> permits. <span class="t-chip">💬 2</span></p>
<p class="t-rulep">3. A client gets no more than <span class="t-ref">2 meals</span> from one cuisine in a week.</p>
<h2>What counts as a better plan</h2>
<p>First, more <span class="t-ref">client favourites</span>. Then a better cuisine match, then a lower cost. After that, fewer repeats, and shorter delivery.</p>
<h2>When there is no plan</h2>
<p>Truss turns off rule 3 first, then rule 2. It never turns off rule 1. Each plan says which rules it turned off.</p>
</article>
<aside><div data-when="sel:none" class="t-comment t-muted">Click a rule with a 💬 mark to read its comments.</div>
<div data-when="sel:capacity"><div class="t-comment"><b>Ops lead</b> · 2 h<p>Some restaurants close early on Fridays. Can Friday have a lower capacity?</p></div>
<div class="t-comment"><b>Agent</b> · 1 h<p>Yes. I can add a capacity for each weekday. That adds 252 variables. <a href="agent.html">Open change request #15</a></p></div>
<input class="t-input" placeholder="Reply" aria-label="Reply"><div class="t-actions" style="margin-top:.4rem"><button class="t-btn small" data-set="sel:none" data-toast="Thread resolved">Resolve</button></div></div></aside></div>
""")

def bar(start, end, label, cls=""):
    # start and end are minutes on a 0..120 axis
    return f'<div class="g-bar {cls}" style="left:{start/1.2:.2f}%;width:{(end-start)/1.2:.2f}%" title="{label}">{label}</div>'

def lane(name, model, bars):
    return f'<div class="g-lane"><div class="g-who"><b>{name}</b><small>{model}</small></div><div class="g-track">{"".join(bars)}</div></div>'

AXIS = '<div class="g-lane g-axis"><div class="g-who"></div><div class="g-track">' + "".join(f'<span style="left:{m/1.2:.2f}%">{m}m</span>' for m in range(0, 121, 20)) + '</div></div>'

def gantt(state):
    if state == "replan":
        a1 = [bar(0, 25, "WI-1 spec", "done"), bar(25, 47, "WI-4 ✕ CI", "bad"), bar(47, 67, "WI-4 fix", "moved")]
        a3 = [bar(0, 40, "WI-3 ruby", "done"), bar(67, 97, "WI-6 rules", "moved")]
        a4 = [bar(97, 109, "WI-7 review", "moved")]
        now = 47
    else:
        a1 = [bar(0, 25, "WI-1 spec"), bar(25, 58, "WI-4 compile", "lock" if state == "plan" else "")]
        a3 = [bar(0, 40, "WI-3 ruby"), bar(58, 88, "WI-6 rules", "wait" if state == "plan" else "")]
        a4 = [bar(88, 100, "WI-7 review")]
        now = None
    a2 = [bar(0, 33, "WI-2 conformance", "done" if state == "replan" else ""), bar(33, 65, "WI-5 solve-wasm")]
    nowline = f'<div class="g-now" style="left:calc(9rem + (100% - 9rem) * {now/120})"><span>now</span></div>' if now else ""
    return f'''<div class="g">{AXIS}
{lane("agent-1", "Opus · high", a1)}
{lane("agent-2", "Sonnet · medium", a2)}
{lane("agent-3", "Sonnet · medium", a3)}
{lane("reviewer", "Opus · high", a4)}
{nowline}</div>'''

GANTT_CSS = """<style>
.g{position:relative;padding:.6rem .85rem .9rem}
.g-lane{display:grid;grid-template-columns:9rem minmax(0,1fr);align-items:center;min-height:2.6rem}
.g-who{display:flex;flex-direction:column;font-size:.78rem}.g-who small{color:var(--muted-foreground);font-size:.68rem}
.g-track{position:relative;height:1.9rem;background-image:linear-gradient(90deg,var(--truss-grid) 1px,transparent 1px);background-size:calc(100% / 6) 100%;border-bottom:1px solid var(--border)}
.g-axis .g-track{height:1.2rem;background:none;border:0}
.g-axis span{position:absolute;transform:translateX(-50%);font-size:.66rem;color:var(--muted-foreground)}
.g-bar{position:absolute;top:.25rem;height:1.4rem;line-height:1.4rem;padding:0 .4rem;border-radius:5px;font-size:.7rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;background:color-mix(in srgb,var(--bd-green) 18%,var(--card));border:1px solid color-mix(in srgb,var(--bd-green) 55%,transparent);color:var(--foreground);box-sizing:border-box}
.g-bar.lock{border-color:var(--truss-warn);background:color-mix(in srgb,var(--truss-warn) 16%,var(--card))}
.g-bar.wait{border:1px dashed var(--truss-warn);background:color-mix(in srgb,var(--truss-warn) 10%,var(--card))}
.g-bar.done{opacity:.55}
.g-bar.bad{border-color:var(--truss-bad);background:color-mix(in srgb,var(--truss-bad) 14%,var(--card))}
.g-bar.moved{border:1.5px solid var(--bd-green);box-shadow:0 0 0 2px color-mix(in srgb,var(--bd-green) 25%,transparent)}
.g-now{position:absolute;top:.4rem;bottom:.5rem;width:0;border-left:2px solid var(--truss-bad)}
.g-now span{position:absolute;top:-.1rem;left:.2rem;font-size:.62rem;color:var(--truss-bad)}
</style>"""

PAGES["fleet"] = dict(
    title="Truss: agent fleet scheduler",
    nav="#/schedules",
    start="fleet:plan",
    banner=("Agent fleet scheduler, in the Benchdog layout", "A lead plans a run of coding agents. CP-SAT places each work item on an agent, keeps two agents off one file, and stays inside the rate limits and the budget. Make the budget tight, or let an agent fail CI to see a replan.",
            [("fleet:tight", "Budget $8"), ("fleet:replan", "WI-4 fails CI")]),
    html=GANTT_CSS + f"""
<div class="t-head"><div><div class="t-crumb">Schedules / Foreman runs</div><h1>Truss M1 build run</h1><p class="t-sub">Each work item is an interval. Each file is a resource that one agent holds at a time. Provider limits and the budget are cumulative constraints. Stage 1 makes the run short, and stage 2 makes it cheap.</p></div>
<div class="t-actions"><span data-when="fleet:plan" class="t-chip ok">optimal · 100 min · $11.40</span><span data-when="fleet:tight" class="t-chip bad">infeasible</span><span data-when="fleet:replan" class="t-chip warn">replanned · 109 min · $12.10</span><button class="t-btn primary" data-toast="Foreman starts 3 agents">Start run</button></div></div>
<div class="t-cols"><div>
<section class="t-card"><div class="t-hd"><h2>Plan</h2><span class="t-small t-muted">0 to 120 min · agents are lanes</span></div>
<div data-when="fleet:plan|tight">{gantt("plan")}</div><div data-when="fleet:replan">{gantt("replan")}</div>
<div data-when="fleet:plan" class="t-callout warn"><b>Why the run takes 100 min, not 82</b>WI-4 and WI-6 both write <span class="t-mono">packages/spec/src/schema.ts</span>. WI-6 waits 18 min for the lock. <div class="t-actions" style="margin-top:.4rem"><button class="t-btn small" data-toast="Agent proposes a split of schema.ts in change request #16">Ask the agent to split the file</button><button class="t-btn small" data-toast="WI-6 now runs after WI-4 on agent-1">Put both on one agent</button></div></div>
<div data-when="fleet:tight" class="t-callout bad"><b>No plan fits $8.</b>These rules cannot all be true:<ul style="margin:.3rem 0 0 1rem;padding:0"><li><b style="display:inline">Budget</b> $8 for the run</li><li><b style="display:inline">Review floor</b>: a work item that touches <span class="t-mono">compile/</span> gets an Opus review</li><li><b style="display:inline">WI-4 quality floor</b> 0.8, which only Opus · high reaches in the history</li></ul><div class="t-actions" style="margin-top:.4rem"><button class="t-btn small" data-set="fleet:plan" data-toast="Budget is $12">Raise the budget to $12</button><button class="t-btn small" data-toast="WI-4 now permits Sonnet · high: $7.60, pass rate 0.71">Permit Sonnet on WI-4</button></div></div>
<div data-when="fleet:replan" class="t-callout warn"><b>WI-4 failed CI at minute 47. Truss planned again in 0.4 s.</b>Running and done work stayed fixed. The last plan was the hint, so only 3 items moved: WI-4 fix, WI-6 and WI-7. The run ends 9 min later.</div>
</section>
<section class="t-card"><h2>Work items and model routing</h2><table class="t-table"><thead><tr><th>Item</th><th>Files</th><th>Model</th><th class="n">Est.</th><th class="n">Pass rate</th><th class="n">Cost</th></tr></thead><tbody>
<tr><td>WI-1 spec</td><td class="t-mono">packages/spec/**</td><td>Opus · high</td><td class="n">25m</td><td class="n">0.92</td><td class="n">$2.80</td></tr>
<tr><td>WI-2 conformance</td><td class="t-mono">conformance/**</td><td>Sonnet · medium</td><td class="n">33m</td><td class="n">0.88</td><td class="n">$1.10</td></tr>
<tr><td>WI-3 ruby</td><td class="t-mono">ruby/**</td><td>Sonnet · medium</td><td class="n">40m</td><td class="n">0.84</td><td class="n">$1.30</td></tr>
<tr><td>WI-4 compile</td><td class="t-mono">compile/**, spec/src/schema.ts</td><td>Opus · high</td><td class="n">33m</td><td class="n">0.81</td><td class="n">$3.10</td></tr>
<tr><td>WI-5 solve-wasm</td><td class="t-mono">solve-wasm/**</td><td>Sonnet · medium</td><td class="n">32m</td><td class="n">0.86</td><td class="n">$1.00</td></tr>
<tr><td>WI-6 rules</td><td class="t-mono">rules/**, spec/src/schema.ts</td><td>Sonnet · medium</td><td class="n">30m</td><td class="n">0.83</td><td class="n">$0.90</td></tr>
<tr><td>WI-7 review</td><td class="t-mono">read only</td><td>Opus · high</td><td class="n">12m</td><td class="n">-</td><td class="n">$1.20</td></tr>
</tbody></table><p class="t-pad t-small t-muted" style="margin:0">Estimates and pass rates come from the Benchdog traces of the last 40 Foreman runs.</p></section>
</div><div>
<section class="t-card"><h2>Resources</h2>
<div class="t-budget"><span>Budget</span><div class="t-meter"><i data-when="fleet:plan" style="width:95%"></i><i data-when="fleet:tight" class="bad" style="width:100%"></i><i data-when="fleet:replan" class="warn" style="width:100%"></i></div><span class="t-mono"><span data-when="fleet:plan">$11.40 / 12</span><span data-when="fleet:tight">$11.40 / 8</span><span data-when="fleet:replan">$12.10 / 12</span></span></div>
<div class="t-budget"><span>Opus at once</span><div class="t-meter"><i style="width:100%"></i></div><span class="t-mono">2 / 2</span></div>
<div class="t-budget"><span>Sonnet at once</span><div class="t-meter"><i style="width:50%"></i></div><span class="t-mono">2 / 4</span></div>
<div class="t-budget"><span>Tokens / min</span><div class="t-meter"><i style="width:62%"></i></div><span class="t-mono">310k / 500k</span></div>
<div class="t-budget"><span>CI runners</span><div class="t-meter"><i style="width:66%"></i></div><span class="t-mono">2 / 3</span></div></section>
<section class="t-card"><h2>Hard rules</h2><table class="t-table"><tbody>
<tr><td>One agent holds a file at a time</td><td><span class="t-chip">hard</span></td></tr>
<tr><td>A stacked PR starts after its base</td><td><span class="t-chip">hard</span></td></tr>
<tr><td>No merge before CI is green</td><td><span class="t-chip">hard</span></td></tr>
<tr><td>Touches <span class="t-mono">compile/</span> → Opus review</td><td><span class="t-chip">p2</span></td></tr></tbody></table></section>
<section class="t-card"><h2>Guardrails (reactive rules)</h2><table class="t-table"><tbody>
<tr><td>PR touches <span class="t-mono">auth/</span></td><td>add <span class="t-mono">security-reviewer</span></td></tr>
<tr><td>3rd CI failure on one item</td><td>stop the agent, page a person</td></tr>
<tr><td>Spend passes 90%</td><td>replan with cheaper models</td></tr></tbody></table>
<div class="t-pad"><a class="t-btn small" href="runs.html">See the rule runs</a></div></section>
</div></div>
""")
