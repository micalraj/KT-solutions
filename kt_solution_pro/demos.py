"""Seven working demo projects for KT Solution (one per service)."""

DEMOS = [
    {"slug": "inventory-billing", "group": "Software development", "icon": "</>",
     "title": "Inventory and Billing Software",
     "text": "Add items to a bill, get GST totals and watch stock reduce automatically."},
    {"slug": "sales-crm", "group": "CRM system", "icon": "◎",
     "title": "Sales Lead Pipeline CRM",
     "text": "Track every lead from new enquiry to won deal on one simple board."},
    {"slug": "business-website", "group": "Website development", "icon": "▭",
     "title": "Business Website",
     "text": "A sample client website with services and a working enquiry form."},
    {"slug": "payment-reminders", "group": "Automation", "icon": "⟳",
     "title": "Payment Reminder Automation",
     "text": "Overdue invoices are found and followed up with one click, no manual work."},
    {"slug": "ask-your-data", "group": "AI integration", "icon": "✦",
     "title": "Ask Your Data Assistant",
     "text": "Type a question in plain words and get answers from your sales data."},
    {"slug": "mis-dashboard", "group": "MIS and data analytics", "icon": "▤",
     "title": "Sales MIS Dashboard",
     "text": "Sales, expenses and profit by region and month, in charts and numbers."},
    {"slug": "gst-accounts", "group": "Accounting and compliance", "icon": "₹",
     "title": "GST and Accounts Manager",
     "text": "Enter sales and purchases and see the GST payable instantly."},
]

DEMO_SHELL = """
<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ d.title }} | {{ company }}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;800&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{--bg:#070a1a;--bg-2:#0e1430;--line:#222c5a;--ink:#ffffff;--crimson:#5b6bff;--crimson-soft:#00c8e8;--silver:#070a1a;--text:#eaf1ff;--muted:#9fb0dc}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--text);font-family:Figtree,system-ui,sans-serif;line-height:1.55;font-size:16px}
h1,h2,h3,h4,.brand{font-family:Sora,system-ui,sans-serif;letter-spacing:-.02em}
a{color:inherit;text-decoration:none}
:focus-visible{outline:3px solid var(--crimson);outline-offset:3px;border-radius:6px}
.wrap{max-width:1160px;margin:0 auto;padding:0 24px}
.bar{border-bottom:1px solid var(--line);background:rgba(7,10,26,.92)}
.bar .wrap{display:flex;align-items:center;justify-content:space-between;height:64px;gap:12px}
.brand{font-weight:800;display:flex;align-items:center;gap:10px}
.brand i{display:grid;place-items:center;width:32px;height:32px;border-radius:9px;background:var(--crimson);color:#fff;font-style:normal;font-size:.85rem}
.back{color:var(--muted)} .back:hover{color:var(--crimson)}
.head{padding:36px 24px 20px;display:grid;grid-template-columns:1fr 340px;gap:32px;align-items:center}
.himg{width:100%;border-radius:16px;border:1px solid var(--line)}
.head small{color:var(--crimson);font-weight:600}
.head h1{font-size:clamp(1.7rem,3.6vw,2.5rem);margin:6px 0}
.head p{color:var(--muted);max-width:60ch}
.tag{display:inline-block;border:1px solid var(--crimson);color:var(--crimson);border-radius:999px;padding:2px 12px;font-size:.8rem;margin-top:12px}
main{padding-bottom:70px}
.two{display:grid;grid-template-columns:1.2fr .8fr;gap:20px}
.panel{background:var(--bg-2);border:1px solid var(--line);border-radius:16px;padding:22px;margin-bottom:20px}
.panel h3{font-size:1.05rem;margin-bottom:14px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin-bottom:20px}
.kpi{background:var(--bg-2);border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.kpi span{color:var(--muted);font-size:.88rem;display:block}
.kpi b{font-family:Sora,sans-serif;font-size:1.5rem}
.kpi.hl{background:var(--crimson);border-color:var(--crimson);color:#fff} .kpi.hl span{color:#cfd8ff}
table{width:100%;border-collapse:collapse;font-size:.95rem}
th{text-align:left;color:var(--muted);font-weight:500;padding:8px 6px;border-bottom:1px solid var(--line)}
td{padding:10px 6px;border-bottom:1px solid var(--line)}
.muted{color:var(--muted)} .low{color:#ff7b72;font-weight:600} .good{color:#12703a;font-weight:600}
.btn{display:inline-block;padding:11px 22px;border-radius:999px;font-weight:600;font-family:Sora,sans-serif;font-size:.9rem;border:0;cursor:pointer;transition:transform .15s}
.btn-main{background:linear-gradient(135deg,#6c63ff,#3d7bff 60%,#00b8ff);color:#fff} .btn-main:hover{transform:translateY(-2px)}
.btn-ghost{background:transparent;border:1.5px solid var(--crimson);color:var(--text)} .btn-ghost:hover{background:var(--crimson);color:#fff}
.sm{padding:6px 14px;font-size:.82rem}
input,select,textarea{padding:11px 14px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--text);font:inherit;max-width:100%}
input:focus,select:focus,textarea:focus{outline:2px solid var(--crimson)}
.row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:12px}
.ok{margin-top:14px;padding:12px 16px;border:1px solid var(--crimson);border-radius:12px;background:rgba(91,107,255,.10);color:var(--ink)}
@media(max-width:860px){.two,.head{grid-template-columns:1fr}.himg{display:none}}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
</style></head>
<body>
<div class="bar"><div class="wrap">
  <a href="/" class="brand"><i>KT</i>{{ company }}</a>
  <a href="/#demos" class="back">← All projects</a>
</div></div>
<div class="wrap head">
  <div>
    <small>{{ d.group }}</small>
    <h1>{{ d.title }}</h1>
    <p>{{ d.text }}</p>
  </div>
  <img class="himg" src="{{ url_for('static', filename='images/' + d.slug + '.svg') }}" alt="">
</div>
<main class="wrap">
{{ body|safe }}
</main>
<script>const inr=n=>'₹'+Math.round(n).toLocaleString('en-IN');</script>
{{ script|safe }}
</body></html>
"""

DEMO_BODIES = {}
DEMO_SCRIPTS = {}

# 1 ---------------------------------------------------------------- Inventory
DEMO_BODIES["inventory-billing"] = """
<div class="two">
  <div class="panel"><h3>Products in stock</h3><table id="pt"></table></div>
  <div class="panel"><h3>Current bill</h3><div id="bill"></div>
    <div class="row"><button class="btn btn-main" id="gen">Generate invoice</button></div>
    <div id="out"></div></div>
</div>"""
DEMO_SCRIPTS["inventory-billing"] = """<script>
let prods=[{n:'LED Bulb 9W',p:120,s:40},{n:'Ceiling Fan',p:1850,s:6},{n:'Extension Board',p:420,s:12},{n:'Switch 6A',p:65,s:3},{n:'Wire 1.5mm (90m)',p:1650,s:8}];
let cart={},inv=1001;
function draw(){
  pt.innerHTML='<tr><th>Item</th><th>Price</th><th>Stock</th><th></th></tr>'+prods.map((x,i)=>
    `<tr><td>${x.n}</td><td>${inr(x.p)}</td><td class="${x.s<5?'low':''}">${x.s}${x.s<5?' · low stock':''}</td><td><button class="btn btn-ghost sm" onclick="add(${i})">Add</button></td></tr>`).join('');
  let sub=0,rows='';
  for(const i in cart){const a=cart[i]*prods[i].p;sub+=a;rows+=`<tr><td>${prods[i].n}</td><td>× ${cart[i]}</td><td>${inr(a)}</td></tr>`}
  bill.innerHTML=rows?`<table>${rows}</table><p style="margin-top:12px">Subtotal ${inr(sub)}<br>GST 18% ${inr(sub*.18)}<br><b>Total ${inr(sub*1.18)}</b></p>`:'<p class="muted">No items yet. Click Add on a product.</p>';
}
function add(i){cart[i]=(cart[i]||0);if(cart[i]<prods[i].s)cart[i]++;draw()}
gen.onclick=()=>{
  const ids=Object.keys(cart).filter(i=>cart[i]>0);if(!ids.length){out.innerHTML='<div class="ok">Add at least one item first.</div>';return}
  let t=0;ids.forEach(i=>{t+=cart[i]*prods[i].p;prods[i].s-=cart[i]});
  out.innerHTML=`<div class="ok">Invoice INV-${inv++} generated for ${inr(t*1.18)}. Stock updated.</div>`;cart={};draw();
};
draw();
</script>"""

# 2 -------------------------------------------------------------------- CRM
DEMO_BODIES["sales-crm"] = """
<div class="kpis"><div class="kpi"><span>Open pipeline</span><b id="k1"></b></div>
<div class="kpi hl"><span>Won deals</span><b id="k2"></b></div><div class="kpi"><span>Total leads</span><b id="k3"></b></div></div>
<div class="panel"><h3>Add a lead</h3><div class="row" style="margin-top:0">
<input id="ln" placeholder="Company name"><input id="lv" type="number" placeholder="Deal value (₹)">
<button class="btn btn-main" id="la">Add lead</button></div></div>
<div id="board" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px"></div>"""
DEMO_SCRIPTS["sales-crm"] = """<script>
let L=[{n:'Arun Traders',v:85000,s:0},{n:'Meena Textiles',v:120000,s:0},{n:'Bright School',v:60000,s:1},{n:'Kumar Hospital',v:240000,s:1},{n:'City Mart',v:95000,s:2}];
const S=['New lead','In discussion','Won'];
function draw(){
  board.innerHTML=S.map((name,si)=>`<div class="panel" style="margin:0"><h3>${name} (${L.filter(l=>l.s===si).length})</h3>`+
   L.map((l,i)=>l.s!==si?'':`<div style="border:1px solid var(--line);border-radius:12px;padding:12px;margin-bottom:10px;background:var(--bg)"><b>${l.n}</b><br><span class="muted">${inr(l.v)}</span><div class="row">`+
   (l.s>0?`<button class="btn btn-ghost sm" onclick="mv(${i},-1)">← Back</button>`:'')+(l.s<2?`<button class="btn btn-main sm" onclick="mv(${i},1)">Move forward →</button>`:'<span class="good">Deal won</span>')+`</div></div>`).join('')+`</div>`).join('');
  k1.textContent=inr(L.filter(l=>l.s<2).reduce((a,l)=>a+l.v,0));
  k2.textContent=inr(L.filter(l=>l.s===2).reduce((a,l)=>a+l.v,0));k3.textContent=L.length;
}
function mv(i,d){L[i].s+=d;draw()}
la.onclick=()=>{if(!ln.value.trim())return;L.push({n:ln.value.trim(),v:+lv.value||0,s:0});ln.value=lv.value='';draw()};
draw();
</script>"""

# 3 ------------------------------------------------------------------ Website
DEMO_BODIES["business-website"] = """
<div style="background:#fff;color:#1d2433;border-radius:16px;overflow:hidden;border:1px solid var(--line)">
  <div style="display:flex;justify-content:space-between;align-items:center;padding:16px 28px;border-bottom:1px solid #e6e9f2;flex-wrap:wrap;gap:8px">
    <b style="font-family:Sora,sans-serif;font-size:1.2rem;color:#b4572b">Sunrise Interiors</b>
    <span style="color:#5b6478">Home · Services · Projects · Contact</span></div>
  <div style="padding:64px 28px;background:linear-gradient(120deg,#fbe9dc,#f6f1ea)">
    <h2 style="font-family:Sora,sans-serif;font-size:clamp(1.7rem,4vw,2.8rem);max-width:16ch;line-height:1.1">Homes designed around the way you live.</h2>
    <p style="margin:14px 0 22px;color:#5b6478;max-width:48ch">Interior design for apartments, villas and offices, from first sketch to final handover.</p>
    <a href="#enq" style="background:#b4572b;color:#fff;padding:12px 26px;border-radius:999px;font-weight:600">Book a free consultation</a></div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;padding:36px 28px">
    <div><h4>Living spaces</h4><p style="color:#5b6478">Warm, practical layouts for families.</p></div>
    <div><h4>Modular kitchens</h4><p style="color:#5b6478">Smart storage and durable finishes.</p></div>
    <div><h4>Office interiors</h4><p style="color:#5b6478">Workspaces that help teams focus.</p></div></div>
  <div id="enq" style="padding:30px 28px 40px;background:#f6f7fb">
    <h3 style="margin-bottom:12px">Send us an enquiry</h3>
    <div class="row" style="margin-top:0"><input id="wn" placeholder="Your name" style="background:#fff;color:#1d2433;border-color:#d5d9e6">
    <input id="wp" placeholder="Phone number" style="background:#fff;color:#1d2433;border-color:#d5d9e6">
    <button class="btn" id="ws" style="background:#b4572b;color:#fff">Send enquiry</button></div><div id="wo"></div></div>
</div>"""
DEMO_SCRIPTS["business-website"] = """<script>
ws.onclick=()=>{wo.innerHTML=wn.value.trim()?`<div class="ok" style="background:#e8f7d4;color:#2c5a0e;border-color:#8bc34a">Thank you, ${wn.value.replace(/</g,'')}. We will call you soon.</div>`:'<div class="ok" style="background:#fdecea;color:#8a2a1c;border-color:#e57373">Please enter your name.</div>'};
</script>"""

# 4 -------------------------------------------------------------- Automation
DEMO_BODIES["payment-reminders"] = """
<div class="kpis"><div class="kpi"><span>Overdue amount</span><b id="k1"></b></div>
<div class="kpi hl"><span>Reminders sent</span><b id="k2"></b></div><div class="kpi"><span>Manual steps needed</span><b>0</b></div></div>
<div class="two"><div class="panel"><h3>Invoices</h3><table id="it"></table></div>
<div class="panel"><h3>Automation</h3><p class="muted">Checks due dates every morning and follows up on overdue invoices.</p>
<div class="row"><button class="btn btn-main" id="run">Run automation now</button><button class="btn btn-ghost" id="rs">Reset</button></div>
<div id="log" style="margin-top:14px"></div></div></div>"""
DEMO_SCRIPTS["payment-reminders"] = """<script>
let I;function init(){I=[{c:'Arun Traders',a:45000,d:12},{c:'Meena Textiles',a:78000,d:5},{c:'Bright School',a:32000,d:-4},{c:'Kumar Hospital',a:120000,d:21},{c:'City Mart',a:18500,d:-9}].map(x=>({...x,sent:false}));log.innerHTML=''}
function draw(){
  it.innerHTML='<tr><th>Customer</th><th>Amount</th><th>Status</th></tr>'+I.map(x=>`<tr><td>${x.c}</td><td>${inr(x.a)}</td><td>${x.d<=0?`<span class="muted">Due in ${-x.d} days</span>`:x.sent?'<span class="good">Reminder sent</span>':`<span class="low">${x.d} days overdue</span>`}</td></tr>`).join('');
  k1.textContent=inr(I.filter(x=>x.d>0).reduce((a,x)=>a+x.a,0));k2.textContent=I.filter(x=>x.sent).length;
}
run.onclick=()=>{const t=I.filter(x=>x.d>0&&!x.sent);t.forEach(x=>{x.sent=true;log.innerHTML+=`<div class="ok">Reminder sent to ${x.c} for ${inr(x.a)} (${x.d} days overdue)</div>`});if(!t.length)log.innerHTML+='<div class="ok">Nothing new to send.</div>';draw()};
rs.onclick=()=>{init();draw()};init();draw();
</script>"""

# 5 --------------------------------------------------------------------- AI
DEMO_BODIES["ask-your-data"] = """
<div class="panel"><h3>Ask a question about your sales</h3>
<div id="chat" style="min-height:220px;max-height:380px;overflow:auto;display:grid;gap:10px;align-content:start"></div>
<div class="row"><button class="btn btn-ghost sm chip">Who is my top customer?</button><button class="btn btn-ghost sm chip">What is the total sales?</button>
<button class="btn btn-ghost sm chip">Which product sells best?</button><button class="btn btn-ghost sm chip">Show sales by month</button></div>
<div class="row"><input id="q" placeholder="Type your question..." style="flex:1;min-width:200px"><button class="btn btn-main" id="ask">Ask</button></div>
<p class="muted" style="margin-top:12px;font-size:.88rem">Answers come from the sample data shown here. The real version connects to your own business data.</p></div>"""
DEMO_SCRIPTS["ask-your-data"] = """<script>
const D=[{c:'Arun Traders',p:'Ceiling Fan',a:92500,m:'Oct'},{c:'Meena Textiles',p:'LED Bulb',a:48000,m:'Oct'},{c:'Kumar Hospital',p:'Extension Board',a:156000,m:'Nov'},{c:'Arun Traders',p:'Wire',a:66000,m:'Nov'},{c:'City Mart',p:'Ceiling Fan',a:74000,m:'Nov'},{c:'Meena Textiles',p:'Ceiling Fan',a:58000,m:'Dec'}];
const sum=k=>{const o={};D.forEach(x=>o[x[k]]=(o[x[k]]||0)+x.a);return o};
const top=o=>Object.entries(o).sort((a,b)=>b[1]-a[1]);
function answer(t){t=t.toLowerCase();
  if(/customer|client|party/.test(t)){const [n,v]=top(sum('c'))[0];return `Your top customer is ${n} with ${inr(v)} in sales.`}
  if(/product|item|sells/.test(t)){const [n,v]=top(sum('p'))[0];return `${n} is your best seller, bringing in ${inr(v)}.`}
  if(/month/.test(t))return 'Sales by month: '+Object.entries(sum('m')).map(([m,v])=>`${m} ${inr(v)}`).join(', ')+'.';
  if(/total|overall|sales/.test(t))return `Total sales are ${inr(D.reduce((a,x)=>a+x.a,0))} across ${D.length} orders.`;
  return 'I can answer about customers, products, months and total sales. Try one of the suggestions.'}
function say(w,t){const d=document.createElement('div');d.textContent=t;d.style.cssText='padding:10px 14px;border-radius:12px;max-width:80%;'+(w?'justify-self:end;color:#fff;background:var(--crimson)':'background:var(--bg);border:1px solid var(--line)');chat.appendChild(d);chat.scrollTop=chat.scrollHeight}
function go(t){if(!t.trim())return;say(1,t);setTimeout(()=>say(0,answer(t)),350);q.value=''}
ask.onclick=()=>go(q.value);q.onkeydown=e=>{if(e.key==='Enter')go(q.value)};
document.querySelectorAll('.chip').forEach(b=>b.onclick=()=>go(b.textContent));
say(0,'Hello! Ask me anything about your sales.');
</script>"""

# 6 ------------------------------------------------------------------- MIS
DEMO_BODIES["mis-dashboard"] = """
<div class="row" style="margin:0 0 16px"><label class="muted">Region</label>
<select id="rg"><option>All regions</option><option>North</option><option>South</option><option>West</option></select></div>
<div class="kpis"><div class="kpi"><span>Total sales</span><b id="k1"></b></div><div class="kpi"><span>Total expenses</span><b id="k2"></b></div>
<div class="kpi hl"><span>Profit</span><b id="k3"></b></div></div>
<div class="panel"><h3>Monthly sales and expenses</h3><div id="ch" style="display:flex;gap:14px;align-items:flex-end;height:220px"></div>
<p class="muted" style="margin-top:12px;font-size:.88rem"><span style="color:var(--ink)">■</span> Sales &nbsp; <span style="color:var(--crimson-soft)">■</span> Expenses</p></div>"""
DEMO_SCRIPTS["mis-dashboard"] = """<script>
const M=['Jul','Aug','Sep','Oct','Nov','Dec'];
const R={North:{s:[420,460,500,480,560,610],e:[300,310,340,330,370,390]},South:{s:[380,410,450,520,540,590],e:[280,290,300,340,350,380]},West:{s:[300,340,360,390,430,470],e:[240,250,260,280,300,320]}};
function draw(){
  const keys=rg.value==='All regions'?Object.keys(R):[rg.value];
  const s=M.map((_,i)=>keys.reduce((a,k)=>a+R[k].s[i],0)),e=M.map((_,i)=>keys.reduce((a,k)=>a+R[k].e[i],0));
  const ts=s.reduce((a,b)=>a+b),te=e.reduce((a,b)=>a+b),mx=Math.max(...s,...e);
  k1.textContent='₹'+ts+' k';k2.textContent='₹'+te+' k';k3.textContent='₹'+(ts-te)+' k';
  ch.innerHTML=M.map((m,i)=>`<div style="flex:1;text-align:center"><div style="display:flex;gap:4px;align-items:flex-end;height:180px;justify-content:center"><div title="Sales ${s[i]}k" style="width:38%;height:${s[i]/mx*100}%;background:var(--ink);border-radius:6px 6px 0 0"></div><div title="Expenses ${e[i]}k" style="width:38%;height:${e[i]/mx*100}%;background:var(--crimson-soft);border-radius:6px 6px 0 0"></div></div><span class="muted">${m}</span></div>`).join('');
}
rg.onchange=draw;draw();
</script>"""

# 7 ------------------------------------------------------------ GST / Accounts
DEMO_BODIES["gst-accounts"] = """
<div class="kpis"><div class="kpi"><span>Output GST (on sales)</span><b id="k1"></b></div><div class="kpi"><span>Input GST (on purchases)</span><b id="k2"></b></div>
<div class="kpi hl"><span id="kl">GST payable</span><b id="k3"></b></div></div>
<div class="panel"><h3>Add an entry</h3><div class="row" style="margin-top:0">
<select id="vt"><option>Sale</option><option>Purchase</option></select><input id="vp" placeholder="Party name">
<input id="va" type="number" placeholder="Amount before GST"><select id="vr"><option value="5">GST 5%</option><option value="12">GST 12%</option><option value="18" selected>GST 18%</option><option value="28">GST 28%</option></select>
<button class="btn btn-main" id="vb">Add entry</button></div></div>
<div class="panel"><h3>Day book</h3><table id="tb"></table></div>"""
DEMO_SCRIPTS["gst-accounts"] = """<script>
let V=[{t:'Sale',p:'Arun Traders',a:100000,r:18},{t:'Sale',p:'City Mart',a:50000,r:12},{t:'Purchase',p:'Metro Suppliers',a:70000,r:18},{t:'Purchase',p:'Lakshmi Wires',a:30000,r:12}];
function draw(){
  tb.innerHTML='<tr><th>Type</th><th>Party</th><th>Amount</th><th>GST</th><th>Total</th><th></th></tr>'+V.map((v,i)=>`<tr><td class="${v.t==='Sale'?'good':''}">${v.t}</td><td>${v.p}</td><td>${inr(v.a)}</td><td>${inr(v.a*v.r/100)} (${v.r}%)</td><td>${inr(v.a*(1+v.r/100))}</td><td><button class="btn btn-ghost sm" onclick="V.splice(${i},1);draw()">Remove</button></td></tr>`).join('');
  const g=t=>V.filter(v=>v.t===t).reduce((a,v)=>a+v.a*v.r/100,0),o=g('Sale'),n=g('Purchase');
  k1.textContent=inr(o);k2.textContent=inr(n);kl.textContent=o>=n?'GST payable':'Credit carried forward';k3.textContent=inr(Math.abs(o-n));
}
vb.onclick=()=>{if(!vp.value.trim()||!+va.value)return;V.push({t:vt.value,p:vp.value.trim(),a:+va.value,r:+vr.value});vp.value=va.value='';draw()};
draw();
</script>"""
