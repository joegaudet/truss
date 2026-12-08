import sys,re,subprocess
sys.path.insert(0,sys.argv[1]); D=sys.argv[2]
from truss_css import CSS
pages={}
for m in ('truss_pages1','truss_pages2','truss_pages3'): pages.update(__import__(m).PAGES)
for name,p in pages.items():
    f=f'{D}/ui/{name}.html'
    subprocess.run(['npx','@skillsaw/cli','design','mockup',f,'--title',p['title'],'--force'],check=True,capture_output=True)
    s=open(f).read()
    if '<!-- skillsaw:style -->' not in s: s=s.replace('</head>','<!-- skillsaw:style --><!-- /skillsaw:style -->\n</head>',1)
    if '<!-- skillsaw:script -->' not in s: s=s.replace('</body>','<!-- skillsaw:script --><!-- /skillsaw:script -->\n</body>',1)
    label,text,st=p['banner']
    def b(k,v):
        if ' ' not in k: return f'<button class="t-btn small" data-set="{k}">{v}</button>'
        calls=';'.join("window.skillsawUi.set('%s','%s')"%tuple(x.split(':')) for x in k.split())
        return f'<button class="t-btn small" onclick="{calls}">{v}</button>'
    btns=''.join(b(k,v) for k,v in st)
    boot=f'<script>document.body.dataset.start={p["start"]!r};document.querySelectorAll(\'a[href="{p["nav"]}"]\').forEach(a=>{{a.setAttribute("data-active","true");a.setAttribute("aria-current","page")}})</script>'
    banner=f'<div class="ui-banner"><strong>{label}</strong><p>{text}</p><div class="ui-states">{btns}<button class="t-btn small" data-reset>Reset</button></div></div>'
    s=re.sub(r'<!-- skillsaw:content -->.*?<!-- /skillsaw:content -->',lambda m:'<!-- skillsaw:content -->\n'+boot+CSS+banner+p['html']+'\n<!-- /skillsaw:content -->',s,flags=re.S)
    open(f,'w').write(s)
    print(name, len(s))
