CSS = r"""
<style>
.ui-banner{margin:0 0 1rem;padding:.75rem 1rem;border:1px dashed var(--border);border-radius:var(--radius);background:var(--muted);font-size:.85rem}
.ui-banner p{margin:.25rem 0 .5rem}
.ui-states{display:flex;flex-wrap:wrap;gap:.35rem}
.t-btn{display:inline-flex;align-items:center;gap:.35rem;height:2rem;padding:0 .75rem;border:1px solid var(--border);border-radius:calc(var(--radius) - 2px);background:var(--background);color:var(--foreground);font:inherit;font-size:.82rem;cursor:pointer}
.t-btn.primary{background:var(--bd-green);border-color:var(--bd-green);color:#fff}
.t-btn.small{height:1.6rem;padding:0 .5rem;font-size:.75rem}
.t-btn[aria-pressed=true]{outline:2px solid var(--bd-green);outline-offset:1px}
.t-btn:disabled{opacity:.45;cursor:not-allowed}
.t-head{display:flex;align-items:flex-start;justify-content:space-between;gap:1rem;margin-bottom:1rem;flex-wrap:wrap}
.t-head h1{margin:0;font-size:1.35rem}
.t-crumb{font-size:.78rem;color:var(--muted-foreground);margin-bottom:.2rem}
.t-sub{margin:.25rem 0 0;color:var(--muted-foreground);font-size:.85rem;max-width:48rem}
.t-actions{display:flex;gap:.4rem;align-items:center;flex-wrap:wrap}
.t-cols{display:grid;grid-template-columns:minmax(0,1fr) 22rem;gap:1rem;align-items:start}
.t-cols3{display:grid;grid-template-columns:15rem minmax(0,1fr) 19rem;gap:0;border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;background:var(--card)}
.t-cols3>*{min-width:0}
.t-card{border:1px solid var(--border);border-radius:var(--radius);background:var(--card);margin-bottom:1rem}
.t-card>h2,.t-card>.t-hd{display:flex;align-items:center;justify-content:space-between;gap:.5rem;margin:0;padding:.6rem .85rem;border-bottom:1px solid var(--border);font-size:.9rem}
.t-card>.t-hd h2{margin:0;font-size:.9rem}
.t-pad{padding:.75rem .85rem}
.t-table{width:100%;border-collapse:collapse;font-size:.8rem}
.t-table th{text-align:left;font-weight:500;color:var(--muted-foreground);padding:.4rem .6rem;border-bottom:1px solid var(--border);white-space:nowrap}
.t-table td{padding:.45rem .6rem;border-bottom:1px solid var(--border);vertical-align:top}
.t-table tr:last-child td{border-bottom:0}
.t-table tr.hit td{background:color-mix(in srgb,var(--bd-green) 10%,transparent)}
.t-table tr.clash td{background:color-mix(in srgb,var(--truss-bad) 10%,transparent)}
.t-table td.n,.t-table th.n{text-align:right;font-variant-numeric:tabular-nums}
.t-mono{font-family:var(--bd-mono,ui-monospace,monospace);font-size:.78rem}
.t-chip{display:inline-flex;align-items:center;gap:.25rem;padding:.05rem .45rem;border-radius:999px;border:1px solid var(--border);font-size:.7rem;white-space:nowrap;color:var(--foreground)}
.t-chip.ok{border-color:color-mix(in srgb,var(--truss-ok) 45%,transparent);color:var(--truss-ok)}
.t-chip.bad{border-color:color-mix(in srgb,var(--truss-bad) 45%,transparent);color:var(--truss-bad)}
.t-chip.warn{border-color:color-mix(in srgb,var(--truss-warn) 45%,transparent);color:var(--truss-warn)}
.t-chip.accent{border-color:color-mix(in srgb,var(--bd-green) 45%,transparent);color:var(--bd-green)}
.t-chip.lang{font-family:var(--bd-mono,monospace)}
.t-muted{color:var(--muted-foreground)}
.t-small{font-size:.75rem}
.t-ladder{list-style:none;margin:0;padding:0}
.t-ladder li{display:grid;grid-template-columns:1.6rem minmax(0,1fr) auto;gap:.6rem;align-items:start;padding:.6rem .85rem;border-bottom:1px solid var(--border)}
.t-ladder li:last-child{border-bottom:0}
.t-ladder .p{display:grid;place-items:center;width:1.5rem;height:1.5rem;border-radius:6px;background:var(--muted);font-size:.72rem;font-weight:600}
.t-ladder li.off{opacity:.55}
.t-ladder li.off b{text-decoration:line-through}
.t-ladder li.blame{background:color-mix(in srgb,var(--truss-bad) 8%,transparent)}
.t-ladder code{display:block;margin-top:.25rem;white-space:pre-wrap}
.t-sw{position:relative;width:2rem;height:1.1rem;border-radius:999px;background:var(--bd-green);border:0;cursor:pointer}
.t-sw::after{content:"";position:absolute;top:2px;right:2px;width:.85rem;height:.85rem;border-radius:50%;background:#fff}
.t-sw.off{background:var(--border)}.t-sw.off::after{right:auto;left:2px}
.t-states{display:flex;flex-wrap:wrap;gap:.3rem;align-items:center;font-size:.72rem}
.t-states span{padding:.1rem .45rem;border-radius:4px;border:1px solid var(--border);color:var(--muted-foreground)}
.t-states span.on{background:var(--bd-green);border-color:var(--bd-green);color:#fff}
.t-states span.on.bad{background:var(--truss-bad);border-color:var(--truss-bad)}
.t-states i{font-style:normal;color:var(--muted-foreground)}
.t-callout{margin:.75rem .85rem;padding:.6rem .75rem;border-radius:calc(var(--radius) - 2px);border:1px solid var(--border);font-size:.8rem}
.t-callout.bad{border-color:color-mix(in srgb,var(--truss-bad) 45%,transparent);background:color-mix(in srgb,var(--truss-bad) 7%,transparent)}
.t-callout.ok{border-color:color-mix(in srgb,var(--truss-ok) 45%,transparent);background:color-mix(in srgb,var(--truss-ok) 7%,transparent)}
.t-callout.warn{border-color:color-mix(in srgb,var(--truss-warn) 45%,transparent);background:color-mix(in srgb,var(--truss-warn) 7%,transparent)}
.t-callout b{display:block;margin-bottom:.2rem}
.t-spark{display:flex;align-items:flex-end;gap:2px;height:2.5rem;padding:0 .85rem}
.t-spark span{flex:1;background:color-mix(in srgb,var(--bd-green) 55%,transparent);border-radius:2px 2px 0 0}
.t-kv{display:grid;grid-template-columns:auto minmax(0,1fr);gap:.3rem .75rem;font-size:.8rem;padding:.6rem .85rem;margin:0}
.t-kv dt{color:var(--muted-foreground)}.t-kv dd{margin:0}
.t-seg{display:inline-flex;border:1px solid var(--border);border-radius:calc(var(--radius) - 2px);overflow:hidden}
.t-seg button{border:0;border-right:1px solid var(--border);background:var(--background);color:var(--foreground);font:inherit;font-size:.75rem;padding:.3rem .6rem;cursor:pointer}
.t-seg button:last-child{border-right:0}
.t-seg button[aria-pressed=true]{background:var(--bd-green);color:#fff}
.t-code{margin:0;padding:.75rem .85rem;font-family:var(--bd-mono,monospace);font-size:.76rem;line-height:1.55;white-space:pre;overflow:auto;background:var(--muted)}
.t-code .add{display:block;background:color-mix(in srgb,var(--truss-ok) 14%,transparent)}
.t-code .del{display:block;background:color-mix(in srgb,var(--truss-bad) 14%,transparent)}
.t-code .k{color:var(--bd-green)}
.t-tree{list-style:none;margin:0;padding:.4rem 0;font-size:.8rem}
.t-tree li{padding:.25rem .85rem}
.t-tree li.h{font-size:.68rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted-foreground);padding-top:.7rem}
.t-tree li.sel{background:color-mix(in srgb,var(--bd-green) 12%,transparent);border-left:2px solid var(--bd-green)}
.t-pane-h{display:flex;align-items:center;justify-content:space-between;gap:.5rem;padding:.5rem .85rem;border-bottom:1px solid var(--border);font-size:.8rem;font-weight:600}
.t-graph{width:100%;height:auto;display:block;background-image:radial-gradient(var(--truss-grid) 1px,transparent 1px);background-size:16px 16px}
.t-graph .node rect{fill:var(--card);stroke:var(--border);stroke-width:1.2}
.t-graph .node.sel rect{stroke:var(--bd-green);stroke-width:2.2}
.t-graph .node.bad rect{stroke:var(--truss-bad);stroke-width:2.2}
.t-graph .node{cursor:pointer}
.t-graph text{fill:var(--foreground);font-size:12px;font-family:inherit}
.t-graph text.v{fill:var(--bd-green);font-size:10.5px;font-family:var(--bd-mono,monospace)}
.t-graph text.vb{fill:var(--truss-bad);font-size:10.5px;font-family:var(--bd-mono,monospace)}
.t-graph text.m{fill:var(--muted-foreground);font-size:10px}
.t-graph path.e{fill:none;stroke:var(--muted-foreground);stroke-width:1.4}
.t-graph path.eb{fill:none;stroke:var(--truss-bad);stroke-width:2.2;stroke-dasharray:5 4}
.t-budget{display:grid;grid-template-columns:7rem minmax(0,1fr) 6rem;gap:.5rem;align-items:center;font-size:.78rem;padding:.35rem .85rem}
.t-meter{height:.5rem;border-radius:999px;background:var(--muted);overflow:hidden}
.t-meter i{display:block;height:100%;background:var(--bd-green)}
.t-meter i.bad{background:var(--truss-bad)}
.t-meter i.warn{background:var(--truss-warn)}
.t-opts{display:flex;flex-wrap:wrap;gap:.5rem}
.t-opt{display:flex;flex-direction:column;gap:.15rem;min-width:9.5rem;padding:.55rem .7rem;border:1px solid var(--border);border-radius:calc(var(--radius) - 2px);background:var(--background);font:inherit;font-size:.8rem;text-align:left;color:var(--foreground);cursor:pointer}
.t-opt[aria-pressed=true]{border-color:var(--bd-green);box-shadow:0 0 0 1px var(--bd-green)}
.t-opt.blocked{opacity:.55;cursor:not-allowed;border-style:dashed}
.t-opt small{color:var(--muted-foreground);font-size:.7rem}
.t-field{margin-bottom:1rem}
.t-field>b{display:block;font-size:.82rem;margin-bottom:.4rem}
.t-why{border:0;background:none;padding:0;color:var(--bd-green);font:inherit;font-size:.72rem;text-decoration:underline;cursor:pointer}
.t-eval{list-style:none;margin:0;padding:.5rem .85rem;font-size:.78rem;font-family:var(--bd-mono,monospace)}
.t-eval ul{list-style:none;margin:0;padding-left:1.1rem;border-left:1px dashed var(--border)}
.t-eval li{padding:.15rem 0}
.t-eval .y{color:var(--truss-ok)}.t-eval .no{color:var(--truss-bad)}
.t-doc{max-width:46rem;margin:0 auto;font-size:.92rem;line-height:1.6}
.t-doc h2{font-size:1.05rem;margin:1.5rem 0 .5rem}
.t-doc p{margin:.4rem 0}
.t-rulep{position:relative;padding:.35rem .6rem;margin:.3rem -.6rem;border-radius:6px}
.t-rulep:hover,.t-rulep.sel{background:var(--muted)}
.t-rulep.cmt{box-shadow:inset 3px 0 0 var(--truss-warn)}
.t-ref{font-family:var(--bd-mono,monospace);font-size:.8rem;padding:.05rem .3rem;border-radius:4px;background:color-mix(in srgb,var(--bd-green) 12%,transparent);color:var(--bd-green-text,var(--bd-green))}
.t-docwrap{display:grid;grid-template-columns:minmax(0,1fr) 17rem;gap:1.5rem}
.t-comment{border:1px solid var(--border);border-radius:var(--radius);padding:.6rem .7rem;margin-bottom:.6rem;font-size:.78rem;background:var(--card)}
.t-comment b{font-size:.75rem}
.t-chat{display:flex;flex-direction:column;gap:.6rem;padding:.75rem .85rem;font-size:.82rem}
.t-msg{padding:.55rem .7rem;border-radius:var(--radius);background:var(--muted);max-width:95%}
.t-msg.me{align-self:flex-end;background:color-mix(in srgb,var(--bd-green) 14%,transparent)}
.t-input{width:100%;box-sizing:border-box;height:2rem;padding:0 .6rem;border:1px solid var(--border);border-radius:calc(var(--radius) - 2px);background:var(--background);color:var(--foreground);font:inherit;font-size:.8rem}
dialog.t-dialog{border:1px solid var(--border);border-radius:var(--radius);background:var(--card);color:var(--foreground);padding:0;max-width:32rem;width:calc(100% - 2rem)}
dialog.t-dialog::backdrop{background:rgb(0 0 0 / 35%)}
dialog.t-dialog .ui-actions{display:flex;justify-content:flex-end;gap:.4rem;padding:.6rem .85rem;border-top:1px solid var(--border)}
.t-card h2,.t-pane-h h2{margin:0;padding:0;border:0;font-size:.9rem;line-height:1.3}
.t-card>h2{padding:.6rem .85rem;border-bottom:1px solid var(--border)}
.t-card h2::before,.t-card h2::after{content:none;display:none}
.bd-main a:not(.t-btn){color:var(--bd-green-text,var(--bd-green))}
.t-doc h1,.t-doc h2{border:0}
@media (max-width:64rem){.t-cols,.t-cols3,.t-docwrap{grid-template-columns:minmax(0,1fr)}}
</style>
"""
