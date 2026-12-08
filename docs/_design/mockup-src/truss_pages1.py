PAGES = {}

LADDER = """
<ol class="t-ladder">
  <li><span class="p">1</span><div><b>One restaurant for each meal</b> <span class="t-chip">hard</span> <span class="t-chip lang">Benchdog</span><code class="t-mono">sum(assign[meal, *]) == 1</code></div><span class="t-muted t-small">locked</span></li>
  <li class="CAP"><span class="p">2</span><div><b>Daily capacity</b> <span class="t-chip lang">CEL</span><code class="t-mono">meals(restaurant, day) &lt;= restaurant.daily_capacity</code><span class="t-small t-muted">36 restaurants × 5 days</span></div><button class="t-sw" aria-label="Daily capacity is on"></button></li>
  <li class="VAR"><span class="p">3</span><div><b>Cuisine variety</b> <span class="t-chip lang">Benchdog</span><code class="t-mono">count(client, cuisine) &lt;= 2</code></div><button class="t-sw VARSW" aria-label="Cuisine variety"></button></li>
  <li class="SCL"><span class="p">4</span><div><b>Even weekdays</b> <span class="t-chip lang">JDM</span><code class="t-mono">max(per_day) - min(per_day) &lt;= 2</code></div><button class="t-sw off" aria-label="Even weekdays is off"></button></li>
</ol>"""

def ladder(cap="", var="", varsw=""):
    return LADDER.replace('class="CAP"', f'class="{cap}"').replace('class="VAR"', f'class="{var}"').replace("VARSW", varsw).replace('class="SCL"', 'class="off"')

OBJECTIVES = """
<table class="t-table">
<thead><tr><th>#</th><th>Stage</th><th>Sense</th><th class="n">Locked score</th></tr></thead>
<tbody>
<tr><td>1</td><td>Client favourites</td><td>max</td><td class="n"><span data-when="solve:optimal|relaxed">42</span><span data-when="solve:idle|improving|infeasible" class="t-muted">—</span></td></tr>
<tr><td>2</td><td>Cuisine match</td><td>max</td><td class="n"><span data-when="solve:optimal|relaxed">31</span><span data-when="solve:idle|improving|infeasible" class="t-muted">—</span></td></tr>
<tr><td>3</td><td>Lowest cost</td><td>min</td><td class="n"><span data-when="solve:optimal|relaxed">$4,180</span><span data-when="solve:idle|improving|infeasible" class="t-muted">—</span></td></tr>
<tr><td>4</td><td>Fewest repeats</td><td>min</td><td class="n"><span data-when="solve:optimal|relaxed">3</span><span data-when="solve:idle|improving|infeasible" class="t-muted">—</span></td></tr>
<tr><td>5</td><td>Shortest delivery</td><td>min</td><td class="n"><span data-when="solve:optimal|relaxed">18 km</span><span data-when="solve:improving" class="t-muted">stage 3 of 5…</span><span data-when="solve:idle|infeasible" class="t-muted">—</span></td></tr>
</tbody></table>"""

def states(cur):
    order = ["idle", "solving", "improving", "optimal", "infeasible", "timeout"]
    out = []
    for s in order:
        on = " on" if s in cur else ""
        bad = " bad" if s == "infeasible" else ""
        out.append(f'<span class="{on}{bad}">{s}</span>')
    return '<div class="t-states">' + " <i>→</i> ".join(out[:3]) + " <i>→</i> " + " <i>|</i> ".join(out[3:]) + "</div>"

SOLVE_PANEL = f"""
<section class="t-card">
  <div class="t-hd"><h2>Solve</h2><div class="t-seg" role="group" aria-label="Runtime"><button data-set="rt:wasm">WASM worker</button><button data-set="rt:node">Node</button><button data-set="rt:ruby">Ruby</button></div></div>
  <div class="t-pad" data-when="solve:idle">{states(["idle"])}<p class="t-small t-muted">The spec compiles to a <code>CpModelProto</code> in the browser. 5,040 booleans, 212 constraints. Lint: no problems.</p><button class="t-btn primary" data-set="solve:improving">Solve</button></div>
  <div data-when="solve:improving">
    <div class="t-pad">{states(["solving","improving"])}<p class="t-small">Stage 3 of 5: <b>Lowest cost</b>. Each better plan streams in.</p></div>
    <div class="t-spark" aria-label="Objective by solution"><span style="height:20%"></span><span style="height:34%"></span><span style="height:41%"></span><span style="height:57%"></span><span style="height:63%"></span><span style="height:70%"></span><span style="height:74%"></span><span style="height:79%"></span></div>
    <div class="t-pad t-actions"><button class="t-btn" data-set="solve:optimal">Wait for the end</button><button class="t-btn" data-toast="Solve stopped. Truss keeps the best plan.">Stop</button></div>
  </div>
  <div data-when="solve:optimal">
    <div class="t-pad">{states(["optimal"])}</div>
    <dl class="t-kv"><dt>Status</dt><dd><span class="t-chip ok">optimal</span> all 5 stages</dd><dt>Time</dt><dd>4.8 s, 5 solves, 1 thread</dd><dt>Plans</dt><dd>12 clients, 140 meals</dd><dt>Runtime</dt><dd><span data-when="rt:wasm">cp-sat WASM 9.15</span><span data-when="rt:node">Node server, 8 workers</span><span data-when="rt:ruby">Ruby, or-tools gem</span></dd></dl>
    <div class="t-pad t-actions"><a class="t-btn" href="#">Open the plan</a><button class="t-btn" data-set="solve:idle">Solve again</button></div>
  </div>
  <div data-when="solve:infeasible">
    <div class="t-pad">{states(["infeasible"])}</div>
    <div class="t-callout bad"><b>No plan with all the rules on.</b>The groups below cannot all be true. Truss found them with assumption literals, in one single-thread solve.<ul style="margin:.4rem 0 0 1rem;padding:0"><li><b style="display:inline">2 Daily capacity</b>: Tue lunch needs 9 meals, and the 3 restaurants in range have a capacity of 6.</li><li><b style="display:inline">1 One restaurant for each meal</b> (hard)</li></ul></div>
    <div class="t-pad t-actions"><button class="t-btn primary" data-set="solve:relaxed">Relax by priority</button><button class="t-btn" data-open="#explain">Explain more</button></div>
  </div>
  <div data-when="solve:relaxed">
    <div class="t-pad">{states(["optimal"])}</div>
    <div class="t-callout warn"><b>Plan found with one group off.</b>Truss turned off <b style="display:inline">3 Cuisine variety</b> (the lowest priority that frees the plan). Capacity stays on.</div>
    <div class="t-pad t-actions"><button class="t-btn" data-set="solve:idle">Reset</button></div>
  </div>
</section>
<section class="t-card"><h2>Solves of this model</h2>
<table class="t-table"><tbody>
<tr><td class="t-mono">09:42</td><td><span class="t-chip ok">optimal</span></td><td class="t-muted">WASM</td><td class="n">4.8 s</td></tr>
<tr><td class="t-mono">09:31</td><td><span class="t-chip warn">relaxed 3</span></td><td class="t-muted">Ruby</td><td class="n">6.1 s</td></tr>
<tr><td class="t-mono">Mon</td><td><span class="t-chip">timeout</span></td><td class="t-muted">Node</td><td class="n">20.0 s</td></tr>
</tbody></table></section>
<dialog class="t-dialog" id="explain"><div class="t-pad"><b>Why there is no plan</b><p class="t-small">Truss puts one enforcement literal on each group, then asks CP-SAT for the assumptions that are sufficient for infeasibility. The set is small, but CP-SAT does not promise that it is minimal.</p><pre class="t-code">sufficient_assumptions_for_infeasibility
→ [lit(group:capacity), lit(group:one-per-meal)]
slot: tue-lunch  meals: 9  capacity in range: 6</pre></div><div class="ui-actions"><button class="t-btn" data-close>Close</button><button class="t-btn primary" data-close data-set="solve:relaxed">Relax by priority</button></div></dialog>
"""

PAGES["models"] = dict(
    title="Truss: model builder",
    nav="#/models",
    start="solve:idle rt:wasm",
    banner=("Model builder, in the Benchdog layout", "A planner sees a model as a list of rules and objectives, then solves it. Press Solve, or open the infeasible case and relax it by priority.",
            [("solve:infeasible", "Infeasible"), ("solve:relaxed", "Relaxed")]),
    html=f"""
<div class="t-head"><div><div class="t-crumb">Models / catering</div><h1>Weekly catering plan</h1><p class="t-sub">Each meal of each client gets one restaurant. The rules are in priority order: Truss relaxes the lowest priority first. The objectives run in stages, and each stage locks the score of the stage before it.</p></div>
<div class="t-actions"><span class="t-chip accent">spec v3</span><button class="t-btn" data-open="#dsl">View as TypeScript</button><a class="t-btn" href="agent.html">Ask the agent</a></div></div>
<div class="t-cols"><div>
<section class="t-card"><div class="t-hd"><h2>Rules, by priority</h2><button class="t-btn small" data-toast="A new rule group opens in the decision table">Add rule</button></div>
<div data-when="solve:idle|improving|optimal">{ladder()}</div>
<div data-when="solve:infeasible">{ladder(cap="blame")}</div>
<div data-when="solve:relaxed">{ladder(var="off", varsw="off")}</div>
</section>
<section class="t-card"><h2>Variables</h2><table class="t-table"><thead><tr><th>Name</th><th>Type</th><th>Index</th><th class="n">Count</th></tr></thead><tbody>
<tr><td class="t-mono">assign</td><td>bool</td><td class="t-mono">meal × restaurant</td><td class="n">5,040</td></tr>
<tr><td class="t-mono">daily_meals</td><td>int 0..40</td><td class="t-mono">restaurant × day</td><td class="n">180</td></tr>
<tr><td class="t-mono">cuisine_use</td><td>int</td><td class="t-mono">client × cuisine</td><td class="n">96</td></tr></tbody></table></section>
<section class="t-card"><h2>Objectives, in stages</h2>{OBJECTIVES}</section>
</div><div>{SOLVE_PANEL}</div></div>
<dialog class="t-dialog" id="dsl"><div class="t-pad"><b>The same model in the TypeScript DSL</b></div><pre class="t-code"><span class="k">const</span> plan = model('catering', (m) =&gt; {{
  <span class="k">const</span> assign = m.bools('assign', meals, restaurants)
  m.group('one-per-meal', {{ priority: 1, hard: true }},
    meals.map((meal) =&gt; m.sum(assign.row(meal)).eq(1)))
  m.group('capacity', {{ priority: 2 }}, capacityRules(assign))
  m.group('variety', {{ priority: 3 }}, varietyRules(assign))
  m.stages([maximize(favourites), maximize(cuisineMatch), …])
}})</pre><div class="ui-actions"><button class="t-btn" data-close>Close</button></div></dialog>
""")
