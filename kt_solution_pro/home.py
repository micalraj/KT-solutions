HOME = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ company }} | Software, AI, CRM, Data and Accounting Services</title>
<meta name="description" content="{{ full_name }} builds software, CRM systems, websites, automation and AI, and handles MIS, Tally Prime, GST and tax filing for growing businesses.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600&family=Instrument+Serif:ital@1&family=Fira+Code&display=swap" rel="stylesheet">
<noscript><style>.reveal{opacity:1!important;translate:none!important}</style></noscript>
<style>
{% raw %}
:root{--bg:#04050d;--ink:#eef1ff;--ink2:rgba(226,232,255,.76);--ink3:rgba(205,215,255,.52);--line:rgba(150,170,255,.17);--indigo:#6c63ff;--blue:#3d7bff;--cyan:#00e5ff;--pink:#ff4fd8;
--sans:"Inter Tight",system-ui,sans-serif;--serif:"Instrument Serif",Georgia,serif;--mono:"Fira Code",ui-monospace,monospace;--ease:cubic-bezier(.2,.7,.2,1);--p:0}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:90px}
body{background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.55;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit;border:0;background:none;cursor:pointer}
:focus-visible{outline:3px solid var(--cyan);outline-offset:3px;border-radius:8px}
em{font-family:var(--serif);font-style:italic;font-weight:400}
.grad{background:linear-gradient(90deg,#a9b5ff,#00e5ff);-webkit-background-clip:text;background-clip:text;color:transparent}
.wrap{max-width:1200px;margin:0 auto;padding:0 28px}
#bar{position:fixed;z-index:60;top:0;left:0;height:3px;width:100%;background:linear-gradient(90deg,var(--indigo),var(--cyan));transform-origin:0 50%;transform:scaleX(0)}

/* scene */
.scene{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden;background:radial-gradient(ellipse at 50% 0%,#0d1233 0%,var(--bg) 62%)}
.aurora{position:absolute;inset:0;filter:hue-rotate(calc(var(--p)*70deg))}
.aurora i{position:absolute;border-radius:50%;filter:blur(60px);animation:drift 18s ease-in-out infinite alternate}
.aurora i:nth-child(1){width:60vw;height:60vw;left:-15vw;top:-22vw;background:radial-gradient(circle,rgba(108,99,255,.5),transparent 62%)}
.aurora i:nth-child(2){width:55vw;height:55vw;right:-14vw;top:8vh;background:radial-gradient(circle,rgba(0,229,255,.34),transparent 62%);animation-delay:-6s}
.aurora i:nth-child(3){width:40vw;height:40vw;left:30vw;bottom:-20vw;background:radial-gradient(circle,rgba(255,79,216,.22),transparent 62%);animation-delay:-11s}
@keyframes drift{to{transform:translate3d(6vw,4vh,0) scale(1.15)}}
.floor{position:absolute;left:-50%;right:-50%;bottom:-8%;height:52%;background-image:linear-gradient(rgba(120,140,255,.25) 1px,transparent 1px),linear-gradient(90deg,rgba(120,140,255,.25) 1px,transparent 1px);background-size:64px 64px;transform:perspective(520px) rotateX(64deg);-webkit-mask-image:linear-gradient(to top,#000,transparent 88%);mask-image:linear-gradient(to top,#000,transparent 88%);animation:flow 3s linear infinite}
@keyframes flow{to{background-position:0 64px}}
.glow{position:absolute;width:460px;height:460px;left:-230px;top:-230px;border-radius:50%;background:radial-gradient(circle,rgba(108,99,255,.2),transparent 62%)}
#fx{position:absolute;inset:0;width:100%;height:100%;display:block}
main{position:relative;z-index:1}

/* nav */
nav{position:fixed;z-index:50;top:16px;left:24px;right:24px;height:58px;display:flex;align-items:center;justify-content:space-between}
.logo{display:flex;align-items:center;gap:12px;font-weight:600;font-size:1.3rem;letter-spacing:-.01em}
.orb{width:32px;height:32px;border-radius:50%;background:radial-gradient(circle at 32% 30%,#fff 0 8%,#bff6ff 22%,#3d7bff 54%,#2a1fae 82%);box-shadow:0 0 22px rgba(0,229,255,.6),inset -4px -5px 10px rgba(10,5,70,.6)}
.menu{position:absolute;left:50%;translate:-50% 0;display:flex;gap:4px;padding:5px;border-radius:14px;background:rgba(14,18,48,.55);border:1px solid var(--line);backdrop-filter:blur(16px) saturate(1.4)}
.menu a{padding:9px 15px;border-radius:9px;font-weight:500;font-size:.95rem;color:var(--ink2);transition:background .25s,color .25s}
.menu a:hover{background:rgba(255,255,255,.1);color:#fff}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:52px;padding:0 26px;border-radius:14px;font-weight:500;white-space:nowrap;transition:transform .25s,box-shadow .3s,background .3s}
.btn:hover{transform:translateY(-2px)}
.fill{background:linear-gradient(135deg,#6c63ff,#3d7bff 60%,#00b8ff);color:#fff;box-shadow:0 10px 34px rgba(80,100,255,.5)}
.fill:hover{box-shadow:0 14px 44px rgba(0,200,255,.5)}
.ghost{border:1px solid rgba(190,205,255,.35);background:rgba(255,255,255,.04)}
.ghost:hover{background:rgba(255,255,255,.12)}
.pill{height:44px;padding:0 20px;border-radius:12px}

/* hero */
.hero{min-height:100svh;display:flex;align-items:center;padding:120px 28px 90px;position:relative}
.hero .in{max-width:1200px;width:100%;margin:0 auto}
.chipline{display:inline-flex;gap:10px;align-items:center;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:rgba(255,255,255,.05);font-family:var(--mono);font-size:.76rem;color:var(--ink2);margin-bottom:26px}
.chipline b{width:8px;height:8px;border-radius:50%;background:#46f0a8;box-shadow:0 0 10px #46f0a8;animation:pulse 2s infinite}
@keyframes pulse{50%{opacity:.35}}
.hero h1{font-weight:300;font-size:clamp(2.8rem,6.4vw,5.9rem);line-height:.98;letter-spacing:-.035em;max-width:800px}
.mask{display:block;overflow:hidden;padding:.04em 0 .12em}
.mask span{display:block;animation:up 1.1s cubic-bezier(.2,.75,.2,1) both}
.mask:nth-child(2) span{animation-delay:.14s}.mask:nth-child(3) span{animation-delay:.28s}
.hero p.sub{max-width:540px;margin:26px 0 36px;font-size:1.2rem;color:var(--ink2)}
.btns{display:flex;gap:12px;flex-wrap:wrap}
.fade{animation:fade 1s cubic-bezier(.2,.75,.2,1) both}
.d1{animation-delay:.55s}.d2{animation-delay:.7s}.d3{animation-delay:.95s}
@keyframes up{from{transform:translateY(105%);opacity:0}}
@keyframes fade{from{opacity:0;transform:translateY(16px)}}
.bubble{position:absolute;right:4%;top:17%;max-width:250px;padding:14px 18px;border-radius:16px 16px 16px 4px;font-size:.95rem;color:var(--ink);background:rgba(16,22,64,.6);border:1px solid rgba(0,229,255,.35);backdrop-filter:blur(14px);box-shadow:0 0 30px rgba(0,229,255,.18)}
.bubble small{display:block;font-family:var(--mono);font-size:.68rem;letter-spacing:.1em;color:var(--cyan);margin-bottom:4px}
.scrollcue{position:absolute;left:50%;bottom:26px;translate:-50% 0;display:flex;flex-direction:column;align-items:center;gap:8px;font-family:var(--mono);font-size:.7rem;color:var(--ink3);letter-spacing:.12em}
.scrollcue i{width:1px;height:34px;background:linear-gradient(var(--cyan),transparent);animation:cue 1.8s ease-in-out infinite}
@keyframes cue{50%{transform:scaleY(.4);transform-origin:top}}

/* marquee */
.marq{overflow:hidden;border-block:1px solid var(--line);padding:20px 0;background:rgba(6,9,28,.45);backdrop-filter:blur(8px);-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.marq div{display:flex;gap:44px;width:max-content;animation:mq 38s linear infinite}
.marq span{font-weight:300;font-size:1.5rem;letter-spacing:-.01em;color:var(--ink2);white-space:nowrap}
.marq span::after{content:"✦";margin-left:44px;color:var(--cyan);font-size:.9rem}
@keyframes mq{to{transform:translateX(-50%)}}

/* sections */
section{position:relative;padding:130px 0}
.eyebrow{font-family:var(--mono);font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--cyan);margin-bottom:18px;display:block}
h2{font-weight:300;font-size:clamp(2.1rem,4.3vw,3.7rem);line-height:1.07;letter-spacing:-.03em}
.lede{color:var(--ink2);font-size:1.15rem;max-width:620px;margin-top:20px}
.head{max-width:820px;margin-bottom:56px}
.reveal{opacity:0;translate:0 34px;transition:opacity 1s var(--ease),translate 1s var(--ease);transition-delay:var(--d,0s)}
.reveal.in{opacity:1;translate:0 0}
.glass{background:linear-gradient(160deg,rgba(255,255,255,.08),rgba(255,255,255,.025));border:1px solid var(--line);box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 24px 60px rgba(0,0,0,.35);backdrop-filter:blur(20px) saturate(1.3);-webkit-backdrop-filter:blur(20px) saturate(1.3)}
.spot{position:relative;overflow:hidden}
.spot::before{content:"";position:absolute;inset:0;background:radial-gradient(420px circle at var(--mx,50%) var(--my,50%),rgba(108,130,255,.26),transparent 45%);opacity:0;transition:opacity .4s;pointer-events:none;z-index:0}
.spot:hover::before{opacity:1}
.spot>*{position:relative;z-index:1}
.tilt{transition:transform .5s var(--ease),border-color .4s;transform-style:preserve-3d}
.tilt:hover{border-color:rgba(0,229,255,.5)}
.chip{display:inline-flex;align-items:center;height:26px;padding:0 10px;border-radius:7px;font-family:var(--mono);font-size:.72rem;color:var(--ink2);background:rgba(255,255,255,.07);border:1px solid var(--line)}
.tags{display:flex;flex-wrap:wrap;gap:7px;margin-top:18px}

.stats{display:grid;grid-template-columns:repeat(4,1fr);border-block:1px solid var(--line);margin-top:56px}
.stats div{padding:26px 22px;border-left:1px solid var(--line)}
.stats div:first-child{border-left:0;padding-left:0}
.stats b{display:block;font-weight:300;font-size:3rem;letter-spacing:-.03em;line-height:1}
.stats span{display:block;color:var(--ink3);font-size:.95rem;margin-top:10px}

/* services */
.svc{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.card{border-radius:18px;padding:30px;display:flex;flex-direction:column;min-height:280px}
.svc .card:nth-child(1),.svc .card:nth-child(6){grid-column:span 2}
.card .ic{font-family:var(--mono);font-size:1.4rem;color:var(--cyan);margin-bottom:auto;padding-bottom:34px;white-space:nowrap}
.card h3{font-weight:400;font-size:1.65rem;letter-spacing:-.02em;line-height:1.15;margin-bottom:10px}
.card p{color:var(--ink2)}
.svc .card.lead{background:linear-gradient(150deg,rgba(108,99,255,.55),rgba(61,123,255,.3) 55%,rgba(0,184,255,.22));border-color:rgba(160,180,255,.4)}
.svc .card.lead .ic{color:#fff}

/* projects */
.proj{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
a.pcard{border-radius:18px;overflow:hidden;display:block}
.pcard img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;background:#0c1230}
.pcard .body{padding:22px 24px 26px}
.pcard small{font-family:var(--mono);font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--cyan)}
.pcard h3{font-weight:400;font-size:1.4rem;letter-spacing:-.02em;margin:8px 0}
.pcard p{color:var(--ink2);font-size:.98rem}
.pcard .go{position:absolute;top:14px;right:14px;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#6c63ff,#00b8ff);color:#fff;font-size:1.1rem;transition:transform .35s;z-index:2}
.pcard:hover .go{transform:rotate(45deg) scale(1.08)}
.proj .pcard:last-child{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;align-items:center}
.proj .pcard:last-child img{height:100%;aspect-ratio:auto;min-height:260px}

/* why, ask, process */
.split{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}
.whys{display:grid;grid-template-columns:1fr 1fr;gap:34px 40px;margin-top:56px}
.whys div{border-left:2px solid var(--indigo);padding-left:20px}
.whys h3{font-weight:500;font-size:1.15rem;margin-bottom:6px}
.whys p{color:var(--ink2);font-size:.98rem}
.askgrid{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}.slot{min-height:440px}
.chat{border-radius:20px;overflow:hidden;max-width:560px;margin-left:auto;width:100%}
.chat .top{display:flex;align-items:center;gap:12px;padding:14px 18px;border-bottom:1px solid var(--line)}
.chat .top b{font-weight:500}.chat .top span{color:var(--ink3);font-size:.85rem}
.chat .top i{margin-left:auto;width:8px;height:8px;border-radius:50%;background:#46f0a8;box-shadow:0 0 10px #46f0a8}
#log{height:300px;overflow:auto;padding:18px;display:grid;gap:10px;align-content:start}
.msg{padding:10px 14px;border-radius:14px;max-width:86%;font-size:.97rem}
.msg.ai{background:rgba(255,255,255,.07);border:1px solid var(--line);border-bottom-left-radius:4px}
.msg.me{justify-self:end;background:linear-gradient(135deg,#6c63ff,#3d7bff);border-bottom-right-radius:4px}
.chat .chips{display:flex;flex-wrap:wrap;gap:8px;padding:0 18px 12px}
.chat .chips button{border:1px solid var(--line);border-radius:999px;padding:7px 13px;font-size:.85rem;color:var(--ink2);transition:background .25s}
.chat .chips button:hover{background:rgba(255,255,255,.12)}
.chat form{display:flex;gap:10px;padding:12px 18px 18px;border-top:1px solid var(--line)}
.chat form input{margin:0}
.chat form .btn{height:48px;padding:0 20px}
.note{color:var(--ink3);font-size:.82rem;padding:0 18px 16px}
.code{font-family:var(--mono);font-size:.85rem;line-height:1.7;color:rgba(190,240,255,.85);white-space:pre;height:300px;overflow:hidden;padding:18px 24px;border-radius:18px}
.code .hd{display:flex;justify-content:space-between;color:var(--ink3);margin-bottom:10px;font-size:.78rem}
.caret{display:inline-block;width:.55em;height:1.1em;background:rgba(190,240,255,.85);vertical-align:-.2em;animation:blink 1s steps(2) infinite}
@keyframes blink{50%{opacity:0}}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-top:64px;counter-reset:s;list-style:none}
.steps li{position:relative;padding-top:24px;counter-increment:s;border-top:1px solid var(--line);color:var(--ink2);font-size:.98rem}
.steps li::before{content:"0" counter(s);display:block;font-family:var(--mono);font-size:.8rem;color:var(--cyan);margin-bottom:10px}
.steps li::after{content:"";position:absolute;top:-1px;left:0;height:2px;width:0;background:linear-gradient(90deg,var(--cyan),transparent);transition:width 1.4s var(--ease)}
.steps.in li::after{width:60%}
.steps b{display:block;color:var(--ink);font-weight:500;font-size:1.15rem;margin-bottom:6px}

/* contact + footer */
form{display:grid;gap:16px}
label{font-weight:500;font-size:.92rem}
input,select,textarea{width:100%;margin-top:6px;padding:14px 16px;border-radius:12px;border:1px solid var(--line);background:rgba(255,255,255,.06);color:var(--ink);font:inherit}
input::placeholder,textarea::placeholder{color:var(--ink3)}
select option{color:#0b1030}
input:focus,select:focus,textarea:focus{outline:2px solid var(--cyan);border-color:transparent}
textarea{min-height:120px;resize:vertical}
.ok{padding:14px 18px;border-radius:12px;margin-bottom:16px;background:rgba(0,229,255,.12);border:1px solid var(--cyan)}
.cta{max-width:1080px;margin:0 auto;border-radius:24px;padding:56px;display:grid;grid-template-columns:1fr 1fr;gap:56px;position:relative;overflow:hidden;background:linear-gradient(160deg,rgba(108,99,255,.3),rgba(8,14,60,.4))}
.cta::before{content:"";position:absolute;top:0;left:15%;right:15%;height:1px;background:linear-gradient(90deg,transparent,rgba(160,240,255,.9),transparent)}
.cta h2{font-size:clamp(2.3rem,4.6vw,3.8rem)}
.cta .info{color:var(--ink2);margin-top:26px}.cta .info a:hover{color:#fff;text-decoration:underline}.fnote{color:var(--ink3);font-size:.85rem}
footer{position:relative;z-index:1;padding:110px 28px 30px}
.fgrid{max-width:1200px;margin:0 auto;display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:40px;padding-bottom:40px;border-bottom:1px solid var(--line)}
footer p{color:var(--ink3);font-size:.95rem;max-width:280px;margin-top:16px}
footer h5{font-family:var(--mono);font-weight:400;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:var(--ink3);margin-bottom:16px}
footer li{list-style:none;margin-bottom:11px;font-size:.95rem;color:var(--ink2)}
footer li a:hover{color:#fff}
.legal{max-width:1200px;margin:0 auto;padding-top:22px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;color:var(--ink3);font-size:.85rem}
.ghostmark{max-width:1200px;margin:24px auto 0;text-align:center;font-weight:300;font-size:clamp(4rem,17vw,15rem);line-height:.82;letter-spacing:-.05em;background:linear-gradient(180deg,rgba(120,150,255,.3),rgba(120,150,255,0) 85%);-webkit-background-clip:text;background-clip:text;color:transparent;user-select:none;white-space:nowrap}

@media(max-width:900px){
  .menu,.bubble,.scrollcue{display:none}
  nav{top:12px;left:16px;right:16px}
  section{padding:90px 0}
  .hero{padding:110px 20px 60px;align-items:flex-start}
  .svc,.split,.cta,.whys,.proj,.askgrid{grid-template-columns:1fr}.slot{display:none}
  .svc .card:nth-child(1),.svc .card:nth-child(6){grid-column:auto}
  .proj .pcard:last-child{display:block}
  .stats,.steps{grid-template-columns:1fr 1fr}
  .stats div:nth-child(3){border-left:0;padding-left:0}
  .stats div:nth-child(n+3){border-top:1px solid var(--line)}
  .cta{padding:34px 22px;gap:30px}
  .fgrid{grid-template-columns:1fr 1fr}.fgrid>div:first-child{grid-column:1/-1}
  .wrap{padding:0 20px}.chat{margin:0}
}
@media(prefers-reduced-motion:reduce){
  *{animation:none!important;transition:none!important}
  .reveal{opacity:1;translate:none}.steps li::after{width:60%}
}
{% endraw %}
</style>
</head>
<body>
<div id="bar"></div>
<div class="scene" aria-hidden="true">
  <div class="aurora"><i></i><i></i><i></i></div>
  <div class="floor" id="floor"></div>
  <div class="glow" id="glow"></div>
  <canvas id="fx"></canvas>
</div>

<nav aria-label="Main">
  <a href="#top" class="logo"><span class="orb"></span>{{ company }}</a>
  <div class="menu"><a href="#services">Services</a><a href="#projects">Projects</a><a href="#why">Why us</a><a href="#ask">Ask KAI</a><a href="#process">Process</a></div>
  <a href="#contact" class="btn fill pill">Get a free quote</a>
</nav>

<main id="top">
  <header class="hero">
    <div class="in">
      <span class="chipline fade"><b></b>Software · AI · Data · Accounts</span>
      <h1><span class="mask"><span>Smart technology,</span></span><span class="mask"><span>built to run</span></span><span class="mask"><span><em class="grad">your business.</em></span></span></h1>
      <p class="sub fade d1">{{ full_name }} builds software, CRM systems, websites, automation and AI, and looks after your data, Tally books and tax filings, all with one expert team.</p>
      <div class="btns fade d2"><a href="#contact" class="btn fill">Get a free quote</a><a href="#projects" class="btn ghost">Explore our projects</a></div>
    </div>
    <div class="bubble fade d3" aria-live="polite"><small>KAI · AI ASSISTANT</small><span id="say"></span></div>
    <div class="scrollcue" aria-hidden="true">SCROLL<i></i></div>
  </header>

  <div class="marq" aria-hidden="true"><div>
    {% for i in range(2) %}{% for s in services %}<span>{{ s.title }}</span>{% endfor %}<span>SQL</span><span>MS Access</span><span>Excel</span><span>Power BI</span><span>Tally Prime</span><span>GST filing</span>{% endfor %}
  </div></div>

  <section id="who">
    <div class="wrap">
      <div class="head reveal">
        <span class="eyebrow">Who we are</span>
        <h2>One team for your <em class="grad">technology</em> and your numbers.</h2>
        <p class="lede">Most companies hire one vendor to build software and another to handle accounts. We do both, so your systems and your books always agree.</p>
        <div class="stats">
          <div><b class="grad">7</b><span>services under one roof</span></div>
          <div><b class="grad">4</b><span>clear steps from brief to launch</span></div>
          <div><b class="grad">1</b><span>team for technology and accounts</span></div>
          <div><b class="grad">1 day</b><span>target reply time for every enquiry</span></div>
        </div>
      </div>
    </div>
  </section>

  <section id="services" style="padding-top:20px">
    <div class="wrap">
      <div class="head reveal">
        <span class="eyebrow">Services</span>
        <h2>Everything your business needs to <em class="grad">run, report</em> and comply.</h2>
        <p class="lede">Use one service or combine them. Everything we build is designed to work together.</p>
      </div>
      <div class="svc">
        {% for s in services %}
        <article class="card glass tilt spot reveal {{ 'lead' if loop.first else '' }}" style="--d:{{ (loop.index0 % 3) * 0.08 }}s">
          <div class="ic" aria-hidden="true">{{ s.icon }}</div>
          <h3>{{ s.title }}</h3>
          <p>{{ s.text }}</p>
          {% if s.tags %}<div class="tags">{% for t in s.tags %}<span class="chip">{{ t }}</span>{% endfor %}</div>{% endif %}
        </article>
        {% endfor %}
      </div>
    </div>
  </section>

  <section id="projects">
    <div class="wrap">
      <div class="head reveal">
        <span class="eyebrow">Our projects</span>
        <h2>One working project for <em class="grad">every</em> service.</h2>
        <p class="lede">Open any project and try it live. Each one shows how we solve a real business problem.</p>
      </div>
      <div class="proj">
        {% for d in demos %}
        <a class="pcard glass tilt spot reveal" style="--d:{{ (loop.index0 % 3) * 0.08 }}s" href="{{ url_for('demo', slug=d.slug) }}">
          <img src="{{ url_for('static', filename='images/' + d.slug + '.svg') }}" alt="{{ d.title }}" loading="lazy">
          <span class="go" aria-hidden="true">→</span>
          <div class="body"><small>{{ d.group }}</small><h3>{{ d.title }}</h3><p>{{ d.text }}</p></div>
        </a>
        {% endfor %}
      </div>
    </div>
  </section>

  <section id="why">
    <div class="wrap">
      <div class="head reveal">
        <span class="eyebrow">Why choose us</span>
        <h2>Why give your project to <em class="grad">KT Solution.</em></h2>
        <p class="lede">We want to be the team you can hand a project to and stop worrying about it. Here is how we earn that trust.</p>
      </div>
      <div class="whys">
        {% for title, text in why %}<div class="reveal" style="--d:{{ (loop.index0 % 2) * 0.08 }}s"><h3>{{ title }}</h3><p>{{ text }}</p></div>{% endfor %}
      </div>
    </div>
  </section>

  <section id="ask">
    <div class="wrap">
      <div class="head reveal">
        <span class="eyebrow">Meet KAI</span>
        <h2>Ask our <em class="grad">AI assistant</em> anything.</h2>
        <p class="lede">KAI answers common questions about our services, filings and projects in seconds. For anything else, send us an enquiry and a person will reply.</p>
      </div>
      <div class="askgrid">
        <div class="slot" aria-hidden="true"></div>
        <div class="chat glass reveal">
          <div class="top"><span class="orb"></span><div><b>KAI</b><br><span>KT Solution assistant</span></div><i></i></div>
          <div id="log" aria-live="polite"></div>
          <div class="chips" id="chips">
            <button type="button">What services do you offer?</button><button type="button">Can you handle GST filing?</button>
            <button type="button">Can you build a CRM?</button><button type="button">How much does a project cost?</button>
          </div>
          <form id="cf"><input id="cq" placeholder="Type your question..." aria-label="Your question"><button class="btn fill" type="submit">Ask</button></form>
          <p class="note">KAI answers common questions using prepared answers.</p>
        </div>
      </div>
    </div>
  </section>

  <section id="process">
    <div class="wrap">
      <div class="split">
        <div class="reveal">
          <span class="eyebrow">How we work</span>
          <h2>From first call to launch in <em class="grad">four clear steps.</em></h2>
          <p class="lede">A written plan and regular demos keep your project on time, on budget and free of surprises.</p>
        </div>
        <div class="code glass reveal" aria-hidden="true"><div class="hd"><span>project_brief.json</span><span>KT Solution</span></div><span id="typed"></span><span class="caret"></span></div>
      </div>
      <ol class="steps reveal" id="steps">
        {% for title, text in steps %}<li><b>{{ title }}</b>{{ text }}</li>{% endfor %}
      </ol>
    </div>
  </section>

  <section id="contact" style="padding-top:110px">
    <div class="wrap">
      <div class="cta glass reveal">
        <div>
          <span class="eyebrow">Get started</span>
          <h2>Start your project <em class="grad">today.</em></h2>
          <p class="lede" style="margin-top:20px">Share a few details and we will reply within one working day with next steps and a clear estimate.</p>
          <p class="info">Email: <a href="mailto:ktsolution2026@gmail.com">ktsolution2026@gmail.com</a><br>Phone: <a href="tel:+917358567430">+917358567430</a></p>
        </div>
        <div>
          {% if sent %}<div class="ok" role="status">Thanks, {{ sent }}. We received your message and will reply within one working day.</div>{% endif %}
          <form method="post" action="{{ url_for('contact') }}">
            <label>Your name<input name="name" required autocomplete="name" maxlength="60"></label>
            <label>Email<input type="email" name="email" required autocomplete="email"></label>
            <label>What do you need?<select name="service">{% for s in services %}<option>{{ s.title }}</option>{% endfor %}</select></label>
            <label>Project details<textarea name="message" required maxlength="1500"></textarea></label>
            <button class="btn fill" type="submit">Send message</button>
            <p class="fnote">Your details go to our team on WhatsApp. If WhatsApp opens, tap Send to finish.</p>
          </form>
        </div>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="fgrid">
    <div><a href="#top" class="logo"><span class="orb"></span>{{ company }}</a><p>{{ full_name }}: software, AI, data and accounting services for growing businesses.</p></div>
    <div><h5>Services</h5><ul>{% for s in services %}<li><a href="#services">{{ s.title }}</a></li>{% endfor %}</ul></div>
    <div><h5>Projects</h5><ul>{% for d in demos %}<li><a href="{{ url_for('demo', slug=d.slug) }}">{{ d.title }}</a></li>{% endfor %}</ul></div>
    <div><h5>Company</h5><ul><li><a href="#why">Why us</a></li><li><a href="#ask">Ask KAI</a></li><li><a href="#process">How we work</a></li><li><a href="#contact">Contact us</a></li></ul></div>
  </div>
  <div class="legal"><span>© {{ year }} {{ full_name }}. All rights reserved.</span><span>Software · CRM · Websites · Automation · AI · MIS · Tally and tax</span></div>
  <div class="ghostmark" aria-hidden="true">KT Solution</div>
</footer>

<script>
{% raw %}
(function(){
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var bar=document.getElementById('bar'),floor=document.getElementById('floor'),root=document.documentElement;
  function onScroll(){
    var h=innerHeight,max=Math.max(document.documentElement.scrollHeight-h,1),p=scrollY/max;
    bar.style.transform='scaleX('+p+')';root.style.setProperty('--p',p.toFixed(3));
    floor.style.opacity=Math.max(0,1-scrollY/(h*.9));
  }
  addEventListener('scroll',onScroll,{passive:true});onScroll();

  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.15});
  document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});

  var glow=document.getElementById('glow');
  addEventListener('pointermove',function(e){glow.style.transform='translate('+e.clientX+'px,'+e.clientY+'px)'});
  document.querySelectorAll('.spot').forEach(function(el){
    el.addEventListener('pointermove',function(e){var r=el.getBoundingClientRect();el.style.setProperty('--mx',(e.clientX-r.left)+'px');el.style.setProperty('--my',(e.clientY-r.top)+'px')});
  });
  if(!reduce&&matchMedia('(pointer:fine)').matches){
    document.querySelectorAll('.tilt').forEach(function(el){
      el.addEventListener('pointermove',function(e){var r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
        el.style.transform='perspective(900px) rotateX('+(-y*6)+'deg) rotateY('+(x*8)+'deg) translateY(-6px)'});
      el.addEventListener('pointerleave',function(){el.style.transform=''});
    });
  }

  function typer(el,lines,cb){var li=0;(function next(){var s=lines[li%lines.length],i=0;(function step(){el.textContent=s.slice(0,i);if(i<s.length){i++;setTimeout(step,28)}else{li++;setTimeout(next,2600)}})()})()}
  var say=document.getElementById('say');
  var lines=["Hi, I'm KAI, the KT Solution assistant.","I can help you plan a CRM, automation or AI project.","Tell us what you need and we will take it from there."];
  if(reduce)say.textContent=lines[0];else typer(say,lines);

  var txt=['{','  "client": "Your business",','  "needs": ["CRM", "Automation", "GST filing"],','  "plan": {','    "discover": "goals and tools reviewed",','    "design": "screens approved by you",','    "build": "weekly demos",','    "launch": "team trained and supported"','  },','  "status": "ready to start"','}'].join('\n');
  var out=document.getElementById('typed'),started=false;
  function type(){var i=0;(function step(){out.textContent=txt.slice(0,i);if(i<txt.length){var c=txt[i++];setTimeout(step,c==='\n'?140:24)}else setTimeout(function(){i=0;step()},3400)})()}
  if(reduce){out.textContent=txt}else{new IntersectionObserver(function(es,o){if(es[0].isIntersecting&&!started){started=true;type();o.disconnect()}},{threshold:.3}).observe(out.parentNode)}

  var log=document.getElementById('log'),cq=document.getElementById('cq');
  var FAQ=[[/\b(hi|hello|hey)\b/,"Hello! I'm KAI. Ask me about our services, filings, CRM or AI projects."],
  [/gst|tally|tax|return|filing|account/,"Yes. We handle Tally Prime setup, GST filing, income tax filing and annual returns, and keep your records ready if you are asked for them."],
  [/crm|lead|customer/,"We build CRM systems around your sales process, so every lead, follow-up and deal stays in one place."],
  [/\bai\b|chatbot|automat/,"We add AI assistants, document reading and automation to the tools you already use, so repeated work happens by itself."],
  [/website|web site|web page/,"We build fast, responsive websites that explain what you do and bring in enquiries."],
  [/data|mis|excel|power ?bi|sql|access|report|dashboard/,"We turn scattered data into clean MIS reports and dashboards using SQL, MS Access, Excel and Power BI."],
  [/cost|price|how much|quote|time|long|deadline/,"Cost and timing depend on the scope. Send us a few details and we will reply within one working day with a clear plan and estimate."],
  [/service|offer|provide|what do you do/,"We offer software development, CRM systems, website development, automation, AI integration, MIS and data analytics, and Tally Prime with GST and income tax filing."]];
  function add(who,t){var d=document.createElement('div');d.className='msg '+who;d.textContent=t;log.appendChild(d);log.scrollTop=log.scrollHeight}
  function reply(q){var t=q.toLowerCase(),a="I am not sure about that one. Please send us an enquiry below and our team will reply within one working day.";
    for(var i=0;i<FAQ.length;i++){if(FAQ[i][0].test(t)){a=FAQ[i][1];break}}return a}
  function ask(q){q=q.trim();if(!q)return;add('me',q);cq.value='';setTimeout(function(){add('ai',reply(q))},450)}
  document.getElementById('cf').addEventListener('submit',function(e){e.preventDefault();ask(cq.value)});
  document.querySelectorAll('#chips button').forEach(function(b){b.addEventListener('click',function(){ask(b.textContent)})});
  add('ai',"Hello! I'm KAI. Ask me about our services, filings, CRM or AI projects.");
})();
{% endraw %}
</script>

<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script>
<script type="module">
{% raw %}
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
let renderer = null;
try { renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('fx'), alpha: true, antialias: true, powerPreference: 'high-performance' }); } catch (e) {}

if (renderer) {
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;

  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.add(new THREE.HemisphereLight(0xcfd8ff, 0x0a1030, 0.8));
  const key = new THREE.DirectionalLight(0xeaf0ff, 1.8); key.position.set(3, 5, 6); scene.add(key);
  const rim = new THREE.DirectionalLight(0x00e5ff, 3.0); rim.position.set(-5, 0, -3); scene.add(rim);
  const rim2 = new THREE.DirectionalLight(0x8a5cff, 2.2); rim2.position.set(5, -2, -3); scene.add(rim2);

  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 100);
  camera.position.set(0, 0, 10);

  // starfield
  const N0 = 900, pa = new Float32Array(N0 * 3);
  for (let i = 0; i < N0; i++) { pa[i * 3] = (Math.random() - 0.5) * 18; pa[i * 3 + 1] = (Math.random() - 0.5) * 12; pa[i * 3 + 2] = -8 + Math.random() * 11; }
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pa, 3));
  const stars = new THREE.Points(pg, new THREE.PointsMaterial({ color: 0x9db0ff, size: 0.035, transparent: true, opacity: 0.85, depthWrite: false, blending: THREE.AdditiveBlending }));
  scene.add(stars);

  const rig = new THREE.Group(); scene.add(rig);
  const bot = new THREE.Group(); rig.add(bot);

  // materials
  const PM = o => new THREE.MeshPhysicalMaterial(o);
  const white = PM({ color: 0xf3f6ff, roughness: 0.28, metalness: 0.05, clearcoat: 1, clearcoatRoughness: 0.1 });
  const dark = PM({ color: 0x0b0f26, roughness: 0.25, metalness: 0.7, clearcoat: 1, clearcoatRoughness: 0.15 });
  const visorM = PM({ color: 0x02030a, roughness: 0.04, metalness: 0.4, clearcoat: 1, envMapIntensity: 1.7 });
  const glow = new THREE.MeshBasicMaterial({ color: 0x56f4ff, toneMapped: false });
  const glowV = new THREE.MeshBasicMaterial({ color: 0x9a8cff, toneMapped: false });
  const add = (g, m, x = 0, y = 0, z = 0, p = bot) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); p.add(o); return o; };

  // head
  const head = new THREE.Group(); head.position.y = 1.15; bot.add(head);
  add(new THREE.SphereGeometry(0.62, 48, 32), white, 0, 0, 0, head).scale.set(1, 0.92, 0.95);
  add(new THREE.SphereGeometry(0.6, 48, 32), visorM, 0, 0.02, 0.3, head).scale.set(0.93, 0.58, 0.6);
  const eyeL = add(new THREE.CapsuleGeometry(0.05, 0.1, 4, 10), glow, -0.2, 0.06, 0.645, head);
  const eyeR = add(new THREE.CapsuleGeometry(0.05, 0.1, 4, 10), glow, 0.2, 0.06, 0.645, head);
  eyeL.rotation.z = eyeR.rotation.z = Math.PI / 2;
  const mouth = add(new THREE.BoxGeometry(0.2, 0.02, 0.01), glow, 0, -0.13, 0.642, head);
  for (const sx of [-1, 1]) {
    const e = add(new THREE.CylinderGeometry(0.14, 0.14, 0.12, 32), dark, sx * 0.64, 0.02, 0, head); e.rotation.z = Math.PI / 2;
    const r = add(new THREE.TorusGeometry(0.105, 0.012, 8, 40), glow, sx * 0.705, 0.02, 0, head); r.rotation.y = Math.PI / 2;
  }
  add(new THREE.CylinderGeometry(0.015, 0.015, 0.18, 8), dark, 0, 0.7, 0, head);
  const ant = add(new THREE.SphereGeometry(0.045, 16, 12), glowV, 0, 0.82, 0, head);

  // body
  add(new THREE.CylinderGeometry(0.14, 0.18, 0.2, 24), dark, 0, 0.5, 0);
  add(new THREE.CapsuleGeometry(0.5, 0.5, 10, 28), white, 0, -0.12, 0).scale.set(1, 1, 0.78);
  const core = add(new THREE.CylinderGeometry(0.15, 0.15, 0.05, 32), glow, 0, 0, 0.41); core.rotation.x = Math.PI / 2;
  const coreRing = add(new THREE.TorusGeometry(0.22, 0.018, 10, 48), glowV, 0, 0, 0.41);
  add(new THREE.ConeGeometry(0.44, 0.75, 40), dark, 0, -1.0, 0).rotation.x = Math.PI;
  const flame = add(new THREE.ConeGeometry(0.22, 0.7, 24, 1, true), new THREE.MeshBasicMaterial({ color: 0x56f4ff, transparent: true, opacity: 0.55, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }), 0, -1.7, 0);
  flame.rotation.x = Math.PI;
  const haloA = add(new THREE.TorusGeometry(0.7, 0.015, 8, 80), glow, 0, -1.95, 0); haloA.rotation.x = Math.PI / 2;
  const haloB = add(new THREE.TorusGeometry(1.0, 0.01, 8, 100), glowV, 0, -1.95, 0); haloB.rotation.x = Math.PI / 2;
  const under = new THREE.PointLight(0x4df3ff, 6, 8); under.position.set(0, -1.7, 0.5); bot.add(under);

  function arm(sx) {
    const sh = new THREE.Group(); sh.position.set(sx * 0.64, 0.24, 0); bot.add(sh);
    add(new THREE.SphereGeometry(0.2, 24, 16), dark, 0, 0, 0, sh);
    add(new THREE.CapsuleGeometry(0.085, 0.34, 6, 16), white, 0, -0.27, 0, sh);
    const el = new THREE.Group(); el.position.set(0, -0.54, 0); sh.add(el);
    add(new THREE.SphereGeometry(0.1, 16, 12), dark, 0, 0, 0, el);
    add(new THREE.CapsuleGeometry(0.075, 0.3, 6, 16), white, 0, -0.25, 0, el);
    add(new THREE.SphereGeometry(0.11, 20, 14), white, 0, -0.52, 0, el);
    return { sh, el };
  }
  const armR = arm(1), armL = arm(-1);

  // hologram panel
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 340;
  const g2 = cv.getContext('2d'), tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const panel = add(new THREE.PlaneGeometry(1.7, 1.13), new THREE.MeshBasicMaterial({ map: tex, transparent: true, side: THREE.DoubleSide, depthWrite: false, toneMapped: false }), 1.6, 0.4, 0.55);
  panel.rotation.y = -0.35;
  function drawPanel(t) {
    g2.clearRect(0, 0, 512, 340);
    g2.fillStyle = 'rgba(10,20,70,.6)'; g2.fillRect(0, 0, 512, 340);
    g2.strokeStyle = 'rgba(0,229,255,.9)'; g2.lineWidth = 3; g2.strokeRect(2, 2, 508, 336);
    g2.fillStyle = '#7ff3ff'; g2.font = '22px monospace'; g2.fillText('KT SOLUTION  /  LIVE', 22, 40);
    for (let i = 0; i < 8; i++) {
      const h = 40 + (Math.sin(t * 1.6 + i * 0.9) * 0.5 + 0.5) * 140;
      g2.fillStyle = i % 2 ? 'rgba(138,124,255,.9)' : 'rgba(0,229,255,.9)'; g2.fillRect(30 + i * 40, 300 - h, 26, h);
    }
    g2.strokeStyle = '#ffffff'; g2.lineWidth = 3; g2.beginPath();
    for (let x = 0; x <= 150; x += 5) { const y = 150 - Math.sin(x * 0.07 + t * 2) * 26 - x * 0.2; x ? g2.lineTo(360 + x, y) : g2.moveTo(360, y); }
    g2.stroke();
    g2.fillStyle = 'rgba(200,215,255,.7)'; for (let i = 0; i < 4; i++) g2.fillRect(360, 200 + i * 24, 110 - ((i * 23 + Math.floor(t * 3)) % 40), 8);
    tex.needsUpdate = true;
  }

  // orbit rings, data blocks, mini drones
  const ringMat = new THREE.MeshBasicMaterial({ color: 0x7fb2ff, transparent: true, opacity: 0.4 });
  const rings = [2.1, 2.6].map((r, i) => { const m = new THREE.Mesh(new THREE.TorusGeometry(r, 0.008, 8, 200), ringMat); m.rotation.set(1.2 + i * 0.4, 0, i * 0.8); bot.add(m); return m; });
  const NB = 48, blocks = new THREE.InstancedMesh(new THREE.BoxGeometry(0.08, 0.08, 0.08), new THREE.MeshStandardMaterial({ color: 0xdff6ff, emissive: 0x39d5ff, emissiveIntensity: 1, roughness: 0.3 }), NB);
  const nd = Array.from({ length: NB }, (_, i) => ({ r: 2.0 + (i % 3) * 0.45, a: Math.random() * 6.28, sp: (0.18 + Math.random() * 0.3) * (i % 2 ? 1 : -1), y: (Math.random() - 0.5) * 2.4, ph: Math.random() * 6.28, sz: 0.6 + Math.random() * 1.3 }));
  bot.add(blocks);
  const drones = [0, 1].map(i => { const d = new THREE.Group(); add(new THREE.SphereGeometry(0.17, 24, 16), white, 0, 0, 0, d); add(new THREE.SphereGeometry(0.06, 12, 8), glow, 0, 0.02, 0.14, d); bot.add(d); return d; });
  const dummy = new THREE.Object3D();

  // scroll poses (x, y in half-viewport units; s = robot height share of viewport)
  const POSES = [
    { sel: '#top',      off: 0,  x: 0.5,   y: -0.02, s: 0.82, yaw: -0.3,  roll: 0,    m: [0.0, 0.5, 0.4] },
    { sel: '#services', off: .25, x: 0.82, y: -0.5,  s: 0.46, yaw: -0.5,  roll: 0.05, m: [0.6, -0.72, 0.26] },
    { sel: '#projects', off: .3, x: -0.82,  y: -0.5,  s: 0.46, yaw: 0.5,   roll: -0.05, m: [-0.55, -0.72, 0.26] },
    { sel: '#why',      off: .3, x: 0.82,  y: -0.5,  s: 0.46, yaw: -0.4,  roll: 0.04, m: [0.6, -0.72, 0.26] },
    { sel: '#ask',      off: .2, x: -0.5, y: -0.12,  s: 0.62, yaw: 0.3,   roll: -0.03, m: [-0.5, -0.72, 0.26] },
    { sel: '#process',  off: .3, x: 0.82,  y: -0.5,  s: 0.46, yaw: -0.45, roll: 0.04, m: [0.6, -0.72, 0.26] },
    { sel: '#contact',  off: 0,  x: -0.78, y: 0.4,   s: 0.5,  yaw: 0.4,   roll: -0.04, m: [-0.5, -0.72, 0.26] }
  ];
  let pos = [], fh = 1, fw = 1;
  function measure() {
    const h = innerHeight, max = document.documentElement.scrollHeight - h;
    pos = POSES.map((p, i) => { const el = document.querySelector(p.sel); const t = el.getBoundingClientRect().top + scrollY; return i === POSES.length - 1 ? Math.min(t, max) : t + p.off * h; });
    for (let i = 1; i < pos.length; i++) if (pos[i] <= pos[i - 1]) pos[i] = pos[i - 1] + 1;
    renderer.setSize(innerWidth, innerHeight);
    camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix();
    fh = 2 * Math.tan(THREE.MathUtils.degToRad(15)) * 10; fw = fh * camera.aspect;
  }
  addEventListener('resize', measure); addEventListener('load', measure); measure();

  const ease = t => t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  const lerp = (a, b, t) => a + (b - a) * t;
  function target() {
    const y = scrollY, mb = innerWidth <= 900, g = p => mb ? { x: p.m[0], y: p.m[1], s: p.m[2], yaw: p.yaw, roll: p.roll } : p;
    if (y <= pos[0]) return g(POSES[0]);
    if (y >= pos[pos.length - 1]) return g(POSES[POSES.length - 1]);
    let i = 0; while (y > pos[i + 1]) i++;
    const t = ease((y - pos[i]) / (pos[i + 1] - pos[i])), a = g(POSES[i]), b = g(POSES[i + 1]);
    return { x: lerp(a.x, b.x, t), y: lerp(a.y, b.y, t), s: lerp(a.s, b.s, t), yaw: lerp(a.yaw, b.yaw, t), roll: lerp(a.roll, b.roll, t) };
  }

  let tx = 0, ty = 0, px = 0, py = 0;
  addEventListener('pointermove', e => { tx = (e.clientX / innerWidth) * 2 - 1; ty = (e.clientY / innerHeight) * 2 - 1; });
  document.documentElement.addEventListener('pointerleave', () => { tx = 0; ty = 0; });

  const cur = { ...target(), s: 0 };
  let last = performance.now(), t = 0, lastY = scrollY, vel = 0, lastDraw = 0;
  function frame(now) {
    requestAnimationFrame(frame);
    if (document.hidden) { last = now; return; }
    const dt = Math.min((now - last) / 1000, 0.05); last = now;
    const inst = Math.abs(scrollY - lastY) / Math.max(dt, 0.001); lastY = scrollY;
    vel += (inst - vel) * 0.1;
    const speed = Math.min(vel / 1800, 1.4);
    if (!reduce) t += dt;

    const k = reduce ? 1 : 1 - Math.exp(-3.0 * dt), tg = target();
    for (const key of ['x', 'y', 's', 'yaw', 'roll']) cur[key] += (tg[key] - cur[key]) * (key === 's' && !reduce ? 1 - Math.exp(-2.2 * dt) : k);
    rig.position.set(cur.x * fw / 2, cur.y * fh / 2, 0);
    rig.scale.setScalar(Math.max(cur.s, 0.001) * fh / 3.6);
    rig.rotation.set(0, cur.yaw + (reduce ? 0 : Math.sin(0.5 * t) * 0.12), cur.roll);
    bot.position.y = reduce ? 0 : Math.sin(1.1 * t) * 0.09;

    const kh = reduce ? 1 : 1 - Math.exp(-dt / 0.12);
    head.rotation.y += (THREE.MathUtils.clamp(tx - cur.x * 0.5, -1, 1) * 0.55 - head.rotation.y) * kh;
    head.rotation.x += (ty * 0.3 - head.rotation.x) * kh;
    armR.sh.rotation.set(-0.35 + Math.sin(1.4 * t) * 0.08 - speed * 0.5, 0, 0.42);
    armR.el.rotation.x = -1.25 + Math.sin(1.4 * t + 1) * 0.15;
    armL.sh.rotation.set(Math.sin(1.1 * t) * 0.08 + speed * 0.4, 0, -0.3 - Math.sin(0.8 * t) * 0.05);
    armL.el.rotation.x = -0.5 + Math.sin(1.1 * t + 2) * 0.12;
    const bl = (t % 4.2) < 0.12 ? 0.1 : 1; eyeL.scale.x = eyeR.scale.x = bl;
    mouth.scale.x = 0.6 + Math.abs(Math.sin(t * 3)) * 0.8;
    flame.scale.y = 1 + Math.sin(t * 18) * 0.12 + speed * 0.6;
    haloA.scale.setScalar(1 + Math.sin(t * 2) * 0.05); haloB.scale.setScalar(1 + Math.sin(t * 2 + 1) * 0.05);
    coreRing.rotation.z = t * 1.2; ant.scale.setScalar(1 + Math.sin(t * 4) * 0.3);
    under.intensity = 5 + Math.sin(t * 6) * 1.2 + speed * 3;
    panel.position.y = 0.4 + Math.sin(t * 1.3) * 0.05;
    rings.forEach((r, i) => { r.rotation.z += reduce ? 0 : dt * (0.2 + i * 0.15) * (i ? -1 : 1); });
    nd.forEach((n, i) => {
      const a = n.a + t * n.sp;
      dummy.position.set(Math.cos(a) * n.r, n.y + Math.sin(t * 0.8 + n.ph) * 0.1, Math.sin(a) * n.r);
      dummy.rotation.set(t * 0.7 + n.ph, t * 0.5, 0); dummy.scale.setScalar(n.sz);
      dummy.updateMatrix(); blocks.setMatrixAt(i, dummy.matrix);
    });
    blocks.instanceMatrix.needsUpdate = true;
    drones.forEach((d, i) => {
      const a = t * (0.6 + i * 0.15) + i * 3.1;
      d.position.set(Math.cos(a) * 2.3, 0.5 + Math.sin(t * 1.3 + i * 2) * 0.35 - i * 0.9, Math.sin(a) * 1.1 + 0.4);
      d.lookAt(camera.position);
    });
    if (now - lastDraw > 90) { drawPanel(t); lastDraw = now; }

    stars.rotation.y = t * 0.02; stars.position.y = scrollY * 0.0012;
    px += ((-tx * 0.01745) - px) * (reduce ? 1 : 1 - Math.exp(-dt / 0.1));
    py += ((ty * 0.01745) - py) * (reduce ? 1 : 1 - Math.exp(-dt / 0.1));
    camera.rotation.y = px; camera.rotation.x = py;
    renderer.render(scene, camera);
  }
  requestAnimationFrame(frame);
}
{% endraw %}
</script>
</body>
</html>
"""
