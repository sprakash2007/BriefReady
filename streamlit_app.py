"""BriefReady | WEBNEX | Sai Prakash Behera

Launch with streamlit run streamlit_app.py
All BriefReady logic, styles and illustrations are bundled below. Project text
is handled in the browser and is never passed to Python as a widget value.
"""
import streamlit as st

st.set_page_config(page_title="BriefReady", page_icon="📋", layout="wide",
                   initial_sidebar_state="collapsed")
st.html("""
<style>
[data-testid="stMainBlockContainer"] {max-width: none; padding: 3.75rem 0 0;}
[data-testid="stMainBlockContainer"] iframe {
    width: 100%; height: calc(100vh - 3.75rem);
    height: calc(100dvh - 3.75rem); border: 0; display: block;
}
</style>
""")

DOCUMENT = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Review a client request before quoting. Draft a brief, check the deliverables and copy your follow-up questions.">
<title>BriefReady · Project brief builder</title>
<style>
:root{--blue:#244ce3;--ink:#131e3c;--muted:#55627d;--line:#d6deed;--green:#087358;--amber:#995000;--paper:#fff;color:var(--ink);font:16px/1.5 "Segoe UI",Arial,sans-serif}
*{box-sizing:border-box}
body{margin:0;background:#f1f5ff;background-image:radial-gradient(#d9e1f6 .8px,transparent .95px);background-size:20px 20px;min-height:100vh}
[hidden],#toast:empty,#error:empty{display:none!important}
h1,h2,h3,p,blockquote{margin:0}
header{background:white;border-bottom:1px solid var(--line)}
.bar,.row,.actions,.brand,button,h3,label,footer,.note{display:flex;align-items:center;gap:9px}
.bar,.row{justify-content:space-between}
.bar{max-width:1180px;margin:auto;padding:0 40px;height:78px}
.brand{font:bold 29px Georgia,serif;letter-spacing:-1.3px;gap:10px}
button,input,select,textarea{font:inherit;color:inherit}
button,select{cursor:pointer}
button{justify-content:center;background:white;border:1px solid #cbd5e7;border-radius:10px;font-weight:600;padding:10px 17px;line-height:1.35;transition:background .15s,box-shadow .15s,transform .15s}
button:hover{background:#f0f4ff;border-color:#97aced}
button:active{transform:translateY(1px)}
:focus-visible{outline:3px solid #416aff;outline-offset:3px}
button.link,.icon{background:none;border:0;color:var(--blue);font-size:.93rem;padding:8px;gap:6px}
button.link:hover,.icon:hover{background:#edf2ff}
#help{color:#32405f;font-size:.95rem}
main{max-width:1180px;padding:0 40px;margin:auto}
#entry{max-width:926px;margin:auto}
.hero{display:flex;align-items:center;justify-content:space-between;padding:clamp(32px,5vh,62px) 0 31px;gap:14px}
.hero img{width:37%;margin-right:1%}
h1{font:700 clamp(2.5rem,4.55vw,3.95rem)/1.055 Georgia,'Times New Roman',serif;letter-spacing:-.048em;color:#121e3e}
em{color:var(--blue);position:relative;white-space:nowrap}
em:after{content:'';position:absolute;left:0;right:1%;height:10px;bottom:-7px;border-top:4px solid #ff9258;transform:rotate(-1.8deg);border-radius:60%}
.hero p{max-width:510px;font-size:1.13rem;line-height:1.55;color:#455473;margin-top:21px}
.paper{background:white;border:1px solid #cbd6ed;border-radius:19px;box-shadow:0 4px 7px #27427c06,0 14px 32px #2c467914;overflow:hidden}
form{padding:23px 26px 21px}
form .row:first-child{height:31px}
label,h2{font-weight:650;font-size:1.18rem;letter-spacing:-.025em}
label svg{color:var(--blue);width:22px;height:22px}
#request,.answer,.preview{display:block;resize:vertical;width:100%;border:1px solid #ccd5e6;border-radius:11px;padding:16px;margin:14px 0 18px;background:#fbfcff;line-height:1.65}
#request{height:clamp(140px,19vh,220px);min-height:120px;font-size:1.06rem}
#request:focus,.line:focus,.answer:focus{outline:2px solid var(--blue);outline-offset:0;background:#fff}
::placeholder{color:#74819d;opacity:1}
.meta,.hint,footer,.note{font-size:.9rem;color:var(--muted);line-height:1.55}
#count{font-variant-numeric:tabular-nums}
.primary{background:var(--blue);color:white;border-color:#1e40c3;box-shadow:0 3px 5px #254dcb26;padding:12px 21px}
.primary:hover{background:#173ac0;border-color:#1336ac}
#error{color:#a43220;margin-bottom:12px}
.examples{margin-top:29px}
.examples h2{font-size:1.05rem;margin-bottom:13px}
.samples{display:grid;gap:15px;grid-template-columns:repeat(3,1fr)}
.samples button{justify-content:flex-start;text-align:left;padding:12px 19px;gap:15px;border-radius:13px;box-shadow:0 2px 3px #28417308}
.samples img{width:46px;height:46px}
.samples button:hover{transform:translateY(-2px);box-shadow:0 6px 12px #28417313}
footer{justify-content:center;padding:31px 0 25px;text-align:center;font-size:.85rem;gap:7px}
footer svg{width:16px}
svg{flex:none}
.top{margin:33px 0 24px}
.top h1{font-size:2.85rem;outline:none}
.columns{display:grid;grid-template-columns:minmax(0,36fr) minmax(0,64fr);align-items:start;gap:23px}
aside{position:sticky;top:18px}
.source{padding:21px 22px}
blockquote{font:1.14rem/1.65 Georgia,serif;background:#f3f6ff;border-left:3px solid #7d98ff;border-radius:2px 9px 9px 2px;padding:14px 17px;margin:17px 0;white-space:pre-wrap;overflow-wrap:anywhere;max-height:39vh;overflow-y:auto}
blockquote:before{content:'“'}blockquote:after{content:'”'}
mark{background:#ffdf84}
#selection{font-size:.9rem;margin-top:13px;padding:8px 13px}
.note{align-items:flex-start;padding:20px 8px 0}
.note svg{margin-top:2px}
nav{display:flex;border-bottom:1px solid var(--line);background:#fbfcff}
nav button{border:none;border-radius:0;background:none;padding:18px 0;flex:1;color:var(--muted);border-bottom:3px solid transparent}
nav button[aria-pressed=true]{border-bottom-color:var(--blue);color:var(--blue);background:white}
nav button:focus-visible{outline-offset:-4px}
#panel{padding:19px 23px 24px}
.hint{margin-bottom:12px}
.group{padding:12px 0 16px;border-top:1px solid var(--line)}
.group .row{margin-bottom:5px}
h3{font-size:1.07rem;letter-spacing:-.02em}
.green h3{color:var(--green)}.amber h3{color:var(--amber)}.blue h3{color:var(--blue)}.grey h3{color:var(--muted)}
.green h3>svg,.grey h3>svg{background:#d2f6e8;border-radius:50%;padding:1px}
.grey h3>svg{background:#edf0f6}
.finding{display:flex;align-items:flex-start;gap:3px;margin:4px 0}
.line{flex:1;min-width:0;resize:none;border:1px solid transparent;background:transparent;overflow:hidden;border-radius:6px;display:block;padding:6px;line-height:1.45}
.line:hover{background:#f7f9fd;border-color:var(--line)}
.related{width:100%;background:#f3f6ff;margin-bottom:10px}
.icon{padding:7px;color:#687998;margin-top:2px}
.icon:hover{color:var(--blue)}
.small.link{font-size:.88rem;padding:8px 6px}
select{appearance:none;background:#f5f7fd url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='13' height='9'%3E%3Cpath d='M2 2l4 4 4-4' stroke='%23475575' stroke-width='1.6' fill='none'/%3E%3C/svg%3E") no-repeat right 7px center;border:1px solid #dce3f2;margin:4px 3px;padding:4px 24px 4px 8px;font-size:.87rem;border-radius:7px;color:#384966}
input[type=checkbox]{accent-color:var(--blue);width:19px;height:19px;flex:none;margin:9px 4px 0}
.done .line{text-decoration:line-through;color:var(--muted)}
.number{padding:7px 0;color:var(--blue);font-weight:bold}
.answerLabel{margin:0 7px 10px}
dialog{border:none;padding:25px;width:min(540px,94vw);border-radius:18px;color:var(--ink);box-shadow:0 18px 70px #0d1a4840}
dialog>.row:first-child{position:sticky;top:-1px;z-index:2;background:white;box-shadow:0 -27px 0 3px white;padding-bottom:6px}
dialog button,dialog input,dialog textarea,dialog select{scroll-margin-top:84px}
.scopeCard button{min-height:40px}
dialog::backdrop{background:#17294f66}
dialog p{margin:14px 0}
dialog .primary,dialog .link{display:inline-flex;margin:8px 5px 0 0}
.preview{height:51vh}
.answer{height:120px}
#toast{position:fixed;bottom:24px;left:50%;transform:translateX(-50%);background:var(--ink);color:white;padding:12px 20px;border-radius:12px;box-shadow:0 5px 20px #182c5d25;width:max-content;max-width:92vw;z-index:3}
@media(max-width:900px){
  main,.bar{padding:0 23px}.samples button{gap:9px;padding:12px}.samples img{width:39px;height:39px}
  .columns{grid-template-columns:1fr}aside{position:static}.hero img{width:34%;margin:0}.hero p{font-size:1rem}
}
@media(max-width:650px){
  main,.bar{padding:0 16px}.bar{height:64px}.brand{font-size:23px;gap:5px}.brand img{width:29px}
  #help,#reset{font-size:.83rem;padding:5px}.actions{gap:4px}header:has(#reset:not([hidden])) #help{font-size:0;gap:0}
  .hero{padding:33px 0 22px;position:relative}.hero img{display:none}.hero p{font-size:1rem;margin-top:17px}
  h1{font-size:clamp(1.85rem,8.6vw,2.95rem)}em:after{border-width:3px}
  .paper{border-radius:15px}form,.source,#panel{padding:16px}
  #request{height:161px;padding:12px;font-size:1rem;margin:11px 0 15px}
  .primary,.top button{font-size:.94rem;padding:11px 13px}
  .examples{margin-top:21px}.samples{grid-template-columns:1fr;gap:9px}.samples button{padding:8px 16px;gap:13px}
  .samples img{width:36px;height:36px}.examples h2{margin-bottom:10px}
  .top{align-items:flex-start;flex-direction:column;margin:23px 0 17px;gap:14px}.top h1{font-size:2.2rem}
  .top .actions{width:100%;gap:10px}.top button{flex:1}
  .source h2,h3{font-size:1rem}blockquote{font-size:1.05rem;margin:10px 0}.note{display:none}
  nav button{font-size:.91rem}.finding{flex-wrap:wrap}.finding:has(select) .line{flex-basis:100%}
  .finding:has(select){border-bottom:1px dashed #e2e7f1;padding-bottom:6px}
  .finding select{margin-right:auto}.icon{padding:6px}#panel{padding:14px}
  footer{align-items:flex-start;text-align:left}footer svg{margin-top:2px}
}
#undo{color:var(--blue);background:none;border-color:transparent}
#undo:disabled{cursor:default;color:#66718b;opacity:.7;transform:none}
#undo:not(:disabled):hover{background:#e5ecff}
.total{display:inline-flex;align-items:center;justify-content:center;min-width:23px;padding:1px 5px;border-radius:8px;background:#e9effb;font-size:.8rem;font-weight:600;font-variant-numeric:tabular-nums}
nav button[aria-pressed=true] .total{background:var(--blue);color:white}
.secondary.link{margin-top:12px}
.answerLabel,dialog p{overflow-wrap:anywhere}
@media(max-width:650px){
 .top button{padding:10px 5px;gap:5px}
 .top .actions{gap:3px}
 #undo{flex:0 1 auto}
 .top .primary{white-space:nowrap}
 nav button{gap:4px}
 .total{font-size:.75rem;min-width:19px}
}
@media(max-width:380px){
 .bar,main{padding-left:10px;padding-right:10px}
 nav button{font-size:.83rem}
 .top button{font-size:.88rem}
 #undo svg{display:none}
 .source .row{gap:4px}
 .source #revise{font-size:.85rem;padding:4px}
}
/* BriefReady */
.version{font:700 .77rem/1.4 "Segoe UI",Arial,sans-serif;letter-spacing:.015em;background:#e7edff;color:#2548bd;border-radius:7px;padding:3px 7px;align-self:center;margin:3px 0 0 1px}
.samples{grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.samples button{padding:12px 13px;gap:10px;font-size:.94rem}
.samples img{width:42px;height:42px}
footer{flex-wrap:wrap;align-items:center}.footlinks{display:flex;gap:12px;align-items:center;margin-left:10px}
.footlinks a,.footlinks .link{color:#35549b;text-decoration:underline;font-size:.85rem;font-weight:500;padding:4px;line-height:1.5}
aside{position:static}.inbox{margin-top:17px;padding:20px 22px}
.inbox h2{display:flex;align-items:center;gap:7px}.inbox h2 svg{color:var(--blue)}
.inbox .meta{margin:8px 0 14px}.inbox button{font-size:.92rem}
#analyse{background:#eef3ff;border-color:#b9ccff;color:#1e45c0;width:100%}#analyse:hover{background:#dfe8ff}
#changes{margin:6px auto 0}
.message{display:block;border:0;border-top:1px solid var(--line);border-radius:0;color:#435170;font-weight:400;width:100%;padding:10px 3px;text-align:left;text-overflow:ellipsis;white-space:nowrap;overflow:hidden}
#messages{max-height:180px;overflow:auto;margin-top:8px}#messages:empty{display:none}
.tones,.try{display:flex;flex-wrap:wrap;gap:6px}.tones button{font-size:.87rem;padding:8px;flex:auto}
.tones [aria-pressed=true]{background:#e9efff;color:#2043b6;border-color:#8ea8ff}
dialog{width:min(620px,94vw);max-height:90dvh}dialog h2{font:700 1.65rem Georgia,serif;letter-spacing:-.03em}
dialog blockquote{max-height:150px;font-size:1rem}
dialog .preview{height:42vh}
.proposal,.option{display:flex;text-align:left;font-size:1rem;line-height:1.4;letter-spacing:normal;align-items:flex-start;gap:12px;cursor:pointer;margin:7px 0;padding:11px 12px;border:1px solid var(--line);border-radius:10px;overflow-wrap:anywhere}
.proposal:has(:checked){background:#f0f5ff;border-color:#9fb7ff}
.proposal input{margin:3px 0}.proposal p{font-size:.84rem;margin:4px 0 0;font-weight:400}
.tag{font-size:.75rem;font-weight:700;color:var(--blue);display:block;margin-bottom:3px}
.warning,.conflict{background:#fff6e9;border-color:#e6b678}.warning .tag,.conflict h3{color:#924300}
.conflict{padding:14px;border:1px solid #ebc48f;border-radius:12px;margin:10px 0 18px}
.conflict p{margin:6px 0 10px}.option{width:100%;justify-content:flex-start;font-weight:500;font-size:.94rem}
.diff{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:15px 0}
.diff section{padding:13px;border-radius:11px;font-size:.88rem;min-width:0}
.diff p{margin:8px 0 0;line-height:1.45}.minus{background:#fff2ef;color:#843d30}.plus{background:#ebf9f1;color:#096146}
.error{color:#a02c24}.success{margin-top:20px;color:#06624a}
.checks details{border-top:1px solid var(--line);padding:10px 0}.checks summary{font-weight:600;cursor:pointer}.checks p{margin:8px 6px}
@media(max-width:980px){.samples{grid-template-columns:1fr 1fr}.samples button{padding:10px 16px}}
@media(max-width:650px){
 .inbox{padding:15px}.inbox h2{font-size:1rem}.samples{gap:9px}.samples img{width:33px;height:33px}
 .samples button{font-size:.85rem;gap:6px;padding:10px 7px}
 footer{justify-content:flex-start}footer>span{flex:1}.footlinks{width:100%;margin-left:19px}
 dialog{padding:16px}.diff{grid-template-columns:1fr}.tones{gap:4px}.tones button{font-size:.78rem;padding:8px 4px}
 .version{font-size:.68rem;padding:2px 4px}#help{gap:3px}
}
@media(max-width:380px){.samples{grid-template-columns:1fr}.samples button{padding:7px 14px}#help{font-size:0;gap:0}.brand{font-size:21px}.top .actions{flex-wrap:wrap}}
.columns>*{min-width:0}
#messages,.message,.proposal>div{min-width:0;max-width:100%}
@media(max-width:900px){.columns{grid-template-columns:minmax(0,1fr)}}

.shelf{display:flex;align-items:center;justify-content:flex-end;gap:9px;padding:12px 0;flex-wrap:wrap}
.shelf span{margin-right:auto}.shelf button{font-size:.9rem;padding:8px 13px;min-height:36px}
#saveApproval{background:#e8efff;border-color:#b9caf9;color:#153ebc}
#content .versionField{width:100%;margin:6px 0 12px;padding:11px;border:1px solid #adbcd6;border-radius:9px;color:var(--ink);background:white;font:inherit;min-width:0}
#content .saved{padding:12px 0;border-top:1px solid var(--line);overflow-wrap:anywhere}
.saved button{margin:7px 10px 0 0}.diff p{overflow-wrap:anywhere}
@media(max-width:650px){.shelf span{width:100%}.shelf{justify-content:flex-start}.shelf button{flex:1}}
#content,.saved,.diff,.meta,blockquote{overflow-wrap:anywhere}
#requestForm,.paper,aside,.editor{min-width:0}
@media(max-width:700px){
 .top .actions{display:flex;flex-wrap:wrap;justify-content:flex-start;gap:6px}
 .top .actions button{font-size:.83rem;padding:9px}
 .top .actions button svg{display:none}
 .examples>.row{flex-wrap:wrap;gap:3px}
 .shelf button{min-height:42px}
}

.scopeStrip{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 0 20px;padding:14px 18px;border:1px solid #cedafc;border-radius:14px;background:#eff4ff}
.scopeStrip strong{margin-right:14px}
#scopeCounts{color:#465974;font-size:.92rem}
#scopeCheck{color:#2342b8;border-color:#c0ceee;flex:none}
.scopeGroup{margin:18px 0;border-top:1px solid var(--line);padding-top:14px}
.scopeGroup h3{font-size:1rem;margin:0 0 8px;line-height:1.4}
.scopeGroup p{margin:6px 0}
.scopeCard,.evidenceLine{background:#f5f7fd;padding:12px 14px;border-radius:10px;margin:7px 0;overflow-wrap:anywhere;white-space:pre-wrap;line-height:1.4}
.scopeCard strong{font-size:.96rem}
.scopeCard button{margin:3px 0 0;padding:5px 0;text-align:left}
.evidenceLine{border-left:3px solid var(--blue);font-size:.94rem}
.evidenceLine strong{display:block;color:#2845b2;font-size:.84rem;margin-bottom:5px}
.located{outline:2px solid #4868d8;outline-offset:3px;border-radius:8px}
.scopeSteps{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
@media(max-width:880px){#scopeCounts{display:block;font-size:.85rem}.scopeStrip{padding:12px;gap:6px}.scopeStrip strong{margin-right:0}#scopeCheck{padding:10px;font-size:.88rem}}
@media(max-width:480px){.scopeStrip{align-items:stretch;flex-direction:column}.scopeStrip strong{font-size:.95rem}.scopeStrip button{margin-top:4px}}
/* Compact request page and saved versions */
.bar{height:68px;gap:10px}
.brand{font-size:27px}
.brand img{width:35px;height:auto}
#versions{padding:7px 11px;background:#f6f8ff;border-color:#d4dffb;color:#2543ac;font-size:.92rem;gap:7px}
#versions:hover{background:#e9efff}
#versionCount{background:#e2eaff;color:#2445be}
#versions svg{width:17px}
.hero{padding:clamp(22px,4vh,48px) 0 24px;gap:16px}
.hero h1{font-size:clamp(2.35rem,4.3vw,3.7rem);line-height:1.07}
.hero p{margin-top:15px;font-size:1.06rem;max-width:470px;line-height:1.5}
.hero img{width:33%;margin-right:2%}
#requestForm{padding:20px 24px}
#request{height:clamp(127px,18vh,208px);margin:11px 0 15px}
#requestForm .bottom{gap:14px}
.inputStatus{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
#count{white-space:nowrap}
#recovery{font-size:.82rem}
.inputStatus #recovery{border-left:1px solid var(--line);padding-left:12px}
.examples{margin-top:22px}
.examples h2{margin-bottom:11px}
.samples{grid-template-columns:repeat(5,minmax(0,1fr));gap:11px}
.samples button{padding:11px 13px;gap:10px;font-size:.94rem;min-height:70px;line-height:1.32}
.samples img,.samples svg{width:39px;height:39px;flex:none}
.samples button:hover{background:#fff;border-color:#859cef}
footer{padding:23px 0 18px}
.footlinks{flex-wrap:wrap}
#workspace .top{margin:26px 0 18px}
#workspace .top h1{font-size:2.55rem}
#workspace .top .actions{flex-wrap:wrap}
#workspace #saveApproval{padding:10px 13px}
#workspace .top #recovery{display:block;margin:4px 0 0}
#content .control{display:block;margin:12px 0 0;font-weight:600;letter-spacing:normal;font-size:.95rem}
#content .control input,#content .control textarea,#content .control select{display:block;font-weight:400;width:100%;margin:5px 0 0;border:1px solid #b5c3df;border-radius:9px;background:#fff;min-width:0;padding:10px 12px}
#content .control textarea{resize:vertical;min-height:72px}
#content .control select{height:46px}
#content .control input:focus,#content .control textarea:focus{outline:2px solid var(--blue)}
#content .status{display:inline-flex;align-items:center;background:#edf1fb;color:#445574;padding:3px 9px;border-radius:6px;font-size:.8rem;font-weight:650;margin-right:8px}
#content .status.approved{background:#e0f6ef;color:#066448}
.saved .memo{white-space:pre-wrap;font-size:.94rem;line-height:1.45;margin:7px 0}
.saved .meta{margin:5px 0}
.saved .link{font-size:.88rem;padding:9px}
.saved .link.danger{color:#a73325}
.saved button{font-size:.91rem;padding:8px 12px}
#content .versionPick{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.versionPick label{display:block;min-width:0}
#content .versionPick select{display:block}
.preserved{padding:13px 16px;background:#edf7f4;border-radius:11px;font-size:.94rem;color:#125844;overflow-wrap:anywhere}
.preserved ul{padding-left:18px;margin:5px 0 0}
.preserved li{margin:2px 0}
.changeTitle{margin:6px 0 10px;overflow-wrap:anywhere}
#content .warningText{color:#964300;font-size:.89rem;margin:8px 0}
#content .error:empty{display:none}
#content .trialStats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:15px 0}
.trialStats div{border-radius:12px;background:#f2f5ff;color:#334878;padding:12px;font-size:.86rem}
.trialStats strong{display:block;font-size:1.4rem;color:#162d80}
#trialBanner{background:#e4edff;border-bottom:1px solid #bfd0fd}
#trialBanner .row{flex-wrap:wrap;max-width:1000px;margin:auto;padding:9px 20px;color:#163784}
#trialBanner span{font-variant-numeric:tabular-nums}
#trialBanner button{padding:7px 12px;font-size:.92rem}
#trialBanner p{font-size:.88rem;flex:1 1 260px}
.trialRows{max-height:190px;overflow:auto}
.trialRows .meta{font-size:.85rem}
.trialRows div{border-top:1px solid #dfe5f3;padding:9px 0}
#content .trialActions{display:flex;flex-wrap:wrap;align-items:center;gap:6px}
#content .trialActions button{margin:5px 0;font-size:.91rem}
#content .trialActions .danger{color:#9a291c}
body.testing .examples,body.testing #versions,body.testing #saveApproval,body.testing #reset,body.testing #trialBtn{display:none!important}
#content .lineBreaks{white-space:pre-wrap}
@media(max-width:970px){
 .samples button{font-size:.89rem;gap:7px;padding:8px}
 .samples img,.samples svg{width:33px;height:33px}
 .hero p{font-size:1rem}
 #workspace .top{flex-direction:column;align-items:stretch;gap:12px}
 #workspace .top .actions{justify-content:flex-start}
}
@media(max-width:775px){
 .samples{grid-template-columns:repeat(6,minmax(0,1fr))}
 .samples button{grid-column:span 2;min-height:58px;padding:8px 13px}
 .samples button:nth-child(n+4){grid-column:span 3}
 .inputStatus{gap:3px;flex-direction:column;align-items:flex-start}
 .inputStatus #recovery{padding:0;border:none}
 #requestForm .primary{flex:none}
 .bar .actions{gap:4px}
}
@media(max-width:650px){
 .bar{height:60px}
 .brand{font-size:23px}
 .brand img{width:29px}
 #versions{padding:7px;font-size:.84rem;gap:4px}
 #versions svg{display:none}
 #help{font-size:0;gap:0;padding:7px}
 #help svg{width:21px;height:21px}
 .hero{padding:24px 0 18px}
 .hero h1{font-size:clamp(1.87rem,8.55vw,2.9rem)}
 .hero p{font-size:.96rem;margin-top:13px}
 #requestForm{padding:15px}
 #request{font-size:1rem;height:147px;margin:10px 0 13px}
 #requestForm .bottom{gap:8px;flex-wrap:wrap}
 #requestForm .primary{padding:11px 12px;gap:5px}
 .inputStatus{display:contents}
 .inputStatus #recovery{order:3;width:100%;font-size:.77rem}
 .samples{grid-template-columns:repeat(2,minmax(0,1fr));gap:9px}
 .samples button,.samples button:nth-child(n+4){grid-column:auto;padding:8px;line-height:1.25}
 .samples button:last-child{grid-column:1 / -1;justify-content:center;min-height:48px}
 .samples img,.samples svg{width:32px;height:32px}
 footer{padding:20px 0;gap:4px}
 footer>span,.footlinks .link,.footlinks a{font-size:.79rem}
 .footlinks{margin-left:13px;gap:5px}
 #workspace .top{margin:18px 0 13px}
 #workspace .top h1{font-size:2rem}
 #workspace .top .actions{display:grid;grid-template-columns:1fr 1fr;gap:7px}
 #workspace .top .actions button,#workspace #saveApproval{min-height:44px;padding:8px 4px;font-size:.88rem}
 #workspace #undo{order:2}
 #workspace #saveApproval{order:1}
 #workspace #preview{order:3}
 #workspace #copy{order:4}
 #content .versionPick{grid-template-columns:1fr;gap:1px}
 #content .versionPick select{margin:1px 0 5px}
 .trialStats div{padding:8px;font-size:.78rem}
 #trialBanner .row{padding:10px 13px;gap:5px}
 #trialBanner p{order:3;flex-basis:100%}
}
@media(max-width:480px){
 header:has(#reset:not([hidden])) #versions #versionCount{display:none}
 header:has(#reset:not([hidden])) #reset{font-size:.79rem;padding:6px 2px}
 .bar{gap:5px}
}
@media(max-width:375px){
 .brand{font-size:20px;gap:3px;letter-spacing:-1px}
 .brand img{width:23px}
 header:has(#reset:not([hidden])) #versions{font-size:.75rem;padding:6px 3px}
 #help{padding:5px 2px}
 #requestForm .primary svg{display:none}
 .samples button{font-size:.8rem;gap:5px}
 .samples img,.samples svg{width:26px;height:26px}
 #workspace #preview svg{display:none}
}
#mobileNav{display:none}
@media(max-width:900px){
 #mobileNav{display:flex;justify-content:space-between;gap:4px;margin:-9px 0 8px}
 #mobileNav .link{font-size:.85rem;min-height:40px;padding:6px}
}
@media(prefers-reduced-motion:reduce){button, .samples button:hover{transform:none;transition:none}}
</style>
<link rel="icon" href="data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgNDAgNDIiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+CjxyZWN0IHg9IjIiIHk9IjciIHdpZHRoPSIyNyIgaGVpZ2h0PSIzMiIgcng9IjUiIHRyYW5zZm9ybT0icm90YXRlKC05IDE1IDIzKSIgZmlsbD0iIzk4YmFmZiIvPgo8cGF0aCBkPSJNMTIgMkgyN0wzNyAxMlYzNFEzNyAzOCAzMyAzOEgxMlE4IDM4IDggMzRWNlE4IDIgMTIgMiIgZmlsbD0iIzIxNGNlOCIvPgo8cGF0aCBkPSJNMjYgMlYxMFEyNiAxMyAyOSAxM0gzNyIgZmlsbD0iI2I2ZDRmZiIvPgo8cGF0aCBkPSJNMTUgMjJMMjAgMjdMMzAgMTciIGZpbGw9Im5vbmUiIHN0cm9rZT0id2hpdGUiIHN0cm9rZS13aWR0aD0iMy40IiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiLz4KPC9zdmc+Cg==">




</head>
<body>
<header><div class="bar">
<div class="brand"><img src="data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgNDAgNDIiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+CjxyZWN0IHg9IjIiIHk9IjciIHdpZHRoPSIyNyIgaGVpZ2h0PSIzMiIgcng9IjUiIHRyYW5zZm9ybT0icm90YXRlKC05IDE1IDIzKSIgZmlsbD0iIzk4YmFmZiIvPgo8cGF0aCBkPSJNMTIgMkgyN0wzNyAxMlYzNFEzNyAzOCAzMyAzOEgxMlE4IDM4IDggMzRWNlE4IDIgMTIgMiIgZmlsbD0iIzIxNGNlOCIvPgo8cGF0aCBkPSJNMjYgMlYxMFEyNiAxMyAyOSAxM0gzNyIgZmlsbD0iI2I2ZDRmZiIvPgo8cGF0aCBkPSJNMTUgMjJMMjAgMjdMMzAgMTciIGZpbGw9Im5vbmUiIHN0cm9rZT0id2hpdGUiIHN0cm9rZS13aWR0aD0iMy40IiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiLz4KPC9zdmc+Cg==" width="38" height="42" alt="">BriefReady </div>
<div class="actions"><button class="link" id="reset" hidden>New request</button><button id="versions" aria-label="Versions"><i data-icon="layers"></i>Versions <span class="total" id="versionCount">0</span></button><button id="help" aria-label="How it works" class="link"><i data-icon="help"></i>How it works</button></div>
</div></header>
<div id="trialBanner" hidden><div class="row">
<div><strong id="taskTitle"></strong> · <span id="trialTime">0:00</span></div>
<p>Prepare a brief from this sample and download the file.</p>
<button id="finishTrial">Finish trial</button>
</div></div>
<main>
<section id="entry">
<div class="hero">
<div><h1>Turn a messy request<br>into a <em>clear brief.</em></h1>
<p>Turn a client message in English or Hinglish into a checklist, open questions and a brief you can share.</p></div>
<img src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAzOTAgMjE2IiBmaWxsPSJub25lIiBzdHJva2U9IiMxNzI2NGQiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLXdpZHRoPSIyLjYiPgo8ZGVmcz48cGF0dGVybiBpZD0iZG90cyIgd2lkdGg9IjQiIGhlaWdodD0iNCIgcGF0dGVyblVuaXRzPSJ1c2VyU3BhY2VPblVzZSI+PGNpcmNsZSBjeD0iMSIgY3k9IjEiIHI9Ii44NSIgc3Ryb2tlPSJub25lIiBmaWxsPSIjMGYyYjhhIi8+PC9wYXR0ZXJuPjwvZGVmcz4KPHBhdGggZD0iTTEzIDE1OEM1MiAxOTcgMTA4IDE0MCA2OCAxMjhDMzggMTE5IDU1IDIwNSAxNTggMTczTTI3NiA3MVEzNTMgMTIzIDM3NyA2MSIgc3Ryb2tlPSIjNjY4M2RmIiBzdHJva2Utd2lkdGg9IjIiIHN0cm9rZS1kYXNoYXJyYXk9IjYgNyIvPgo8ZyB0cmFuc2Zvcm09InJvdGF0ZSg5IDIxNiAxMTMpIj48cmVjdCB4PSIxMzkiIHk9IjM1IiB3aWR0aD0iMTQ1IiBoZWlnaHQ9IjE2MSIgcng9IjgiIGZpbGw9IiMxNDM2YzMiLz48cmVjdCB4PSIxMzQiIHk9IjI5IiB3aWR0aD0iMTQ1IiBoZWlnaHQ9IjE2MSIgcng9IjgiIGZpbGw9IiMzODY1ZmYiLz48cGF0aCBkPSJNMTkxIDQwSDI3MFYxODBIMTgwWiIgZmlsbD0idXJsKCNkb3RzKSIgc3Ryb2tlPSJub25lIi8+PC9nPgo8ZyB0cmFuc2Zvcm09InJvdGF0ZSgtOSAxODIgMTA0KSI+CjxwYXRoIGQ9Ik0xMTAgMjNRMTEwIDE2IDExNyAxNkgyMThMMjUwIDQ5VjE3N1EyNTAgMTg0IDI0MyAxODRIMTE3UTExMCAxODQgMTEwIDE3N1oiIGZpbGw9IiNmZmZlZjkiLz4KPHBhdGggZD0iTTIxOCAxNlY0MlEyMTggNDkgMjI1IDQ5SDI1MCIgZmlsbD0iI2M3ZDhmZiIvPgo8cGF0aCBkPSJNMTMyIDQzSDE4OCIgc3Ryb2tlLXdpZHRoPSI3IiBzdHJva2U9IiMyNDRlZWYiLz4KPHBhdGggZD0iTTEzMiA1NkgxNzBNMTU5IDg0SDIyMk0xNTkgMTE1SDIwNE0xNTkgMTQ2SDIxOSIgc3Ryb2tlLXdpZHRoPSI0Ii8+CjxwYXRoIGQ9Ik0xNTkgOTNIMTk2TTE1OSAxMjRIMjIyTTE1OSAxNTVIMTkzIiBzdHJva2U9IiNiMWMwZGYiIHN0cm9rZS13aWR0aD0iMyIvPgo8ZyBmaWxsPSIjYzVmM2UxIiBzdHJva2Utd2lkdGg9IjIiPjxyZWN0IHg9IjEyOSIgeT0iNzciIHdpZHRoPSIxNyIgaGVpZ2h0PSIxNyIgcng9IjMiLz48cmVjdCB4PSIxMjkiIHk9IjEwOCIgd2lkdGg9IjE3IiBoZWlnaHQ9IjE3IiByeD0iMyIvPjxyZWN0IHg9IjEyOSIgeT0iMTM5IiB3aWR0aD0iMTciIGhlaWdodD0iMTciIHJ4PSIzIiBmaWxsPSIjZmZkZjk1Ii8+PC9nPgo8cGF0aCBkPSJNMTMzIDg0TDEzOCA4OUwxNTAgNzVNMTMzIDExNUwxMzggMTIwTDE1MCAxMDYiIHN0cm9rZS13aWR0aD0iMy40Ii8+CjwvZz4KPGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMzEgNDcpIHJvdGF0ZSgtNykiPjxwYXRoIGQ9Ik0yNCAwSDU2QzkxIDAgOTAgNDggNTkgNDhINTVMNjIgNjVMMzcgNDhIMjRDLTggNDggLTggMCAyNCAwWiIgZmlsbD0iIzI0NGZmZiIvPjxwYXRoIGQ9Ik0yMiAxOUg2MU0yMiAyOUg0OSIgc3Ryb2tlPSJ3aGl0ZSIgc3Ryb2tlLXdpZHRoPSI0Ii8+PC9nPgo8ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSgzMTEgMzUpIHJvdGF0ZSgzNSkiPjxwYXRoIGQ9Ik0wIDlRMCAwIDggMEgxNlEyNCAwIDI0IDlWMTIzTDEyIDE1MUwwIDEyM1oiIGZpbGw9IiNmZmJhMzgiLz48cGF0aCBkPSJNMCAxOFY5UTAgMCA4IDBIMTZRMjQgMCAyNCA5VjE4WiIgZmlsbD0iI2ZmNzg1MSIvPjxwYXRoIGQ9Ik0wIDE4SDI0VjI2SDBaIiBmaWxsPSIjZmZmIi8+PHBhdGggZD0iTTAgMTIzTDggMTE5TDE2IDEyM0wyNCAxMTlMMTIgMTUxWiIgZmlsbD0iI2ZmZTBiMiIvPjxwYXRoIGQ9Ik04IDE0MUgxNkwxMiAxNTFaIiBmaWxsPSIjMTQyNTRlIi8+PHBhdGggZD0iTTggMjhWMTE5TTE3IDI4VjEyMSIgc3Ryb2tlLXdpZHRoPSIxLjciLz48cGF0aCBkPSJNNSAzMFYxMTYiIHN0cm9rZT0iI2ZmZWM5MSIgc3Ryb2tlLXdpZHRoPSIzIi8+PC9nPgo8ZyB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyOTEgMTU2KSByb3RhdGUoOSkiPjxjaXJjbGUgcj0iMjYiIGZpbGw9IiM3MmRkYjYiLz48cGF0aCBkPSJNLTEyIDBMLTMgOUwxMyAtMTAiIHN0cm9rZS13aWR0aD0iNSIvPjwvZz4KPC9zdmc+Cg==" alt="">
</div>
<form id="requestForm" class="paper">
<div class="row"><label for="request"><i data-icon="chat"></i> Client request</label><button type="button" id="clear" class="link" hidden>Clear</button></div>
<textarea id="request" rows="5" aria-describedby="error" placeholder="Paste a client email, chat message or project idea in English or Hinglish…" autocomplete="off"></textarea>
<div id="error" role="alert"></div>
<div class="row bottom"><div class="inputStatus"><span class="meta" id="count">0 / 5,000</span><span id="recovery" role="status" class="meta"></span></div>
<button type="submit" class="primary"><i data-icon="doc"></i>Generate brief</button></div>
</form>
<div class="examples"><div class="row"><h2>Try an example</h2></div><div class="samples">
<button data-demo="0"><img src="data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgNTQgNTIiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgc3Ryb2tlPSIjMjUyNzQ2IiBzdHJva2Utd2lkdGg9IjIiIHN0cm9rZS1saW5lam9pbj0icm91bmQiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCI+CjxwYXRoIGQ9Ik00IDQxUTI1IDQ3IDUwIDQxTDQ0IDQ3SDExWiIgZmlsbD0iI2JjY2ZmZiIvPgo8cGF0aCBkPSJNOCAyM0wzMyAxMVE0NCAxMyA0NiAyMlYzOVEyNyA0MyA4IDM5WiIgZmlsbD0iI2ZmYmQ2NSIvPgo8cGF0aCBkPSJNOCAzMVEyNiAzNCA0NiAzMVYzNVEyNCAzOCA4IDM1WiIgZmlsbD0iI2ZmODc3ZCIgc3Ryb2tlLXdpZHRoPSIxLjUiLz4KPHBhdGggZD0iTTggMjJMMzMgMTBRNDQgMTIgNDYgMjBWMjVRNDEgMzEgMzggMjRRMzMgMzIgMjggMjVRMjIgMzIgMTggMjZRMTIgMzEgOCAyNloiIGZpbGw9IiNmZmYzZGMiLz4KPHBhdGggZD0iTTkgMjJRMjcgMjUgNDYgMjBNMzEgOVEyOSA0IDM2IDIiIGZpbGw9Im5vbmUiLz48Y2lyY2xlIGN4PSIzMCIgY3k9IjEyIiByPSI1IiBmaWxsPSIjZmY2MjUyIi8+PC9zdmc+Cg==" alt="">Bakery website</button>
<button data-demo="1"><img src="data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgNTQgNTIiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgc3Ryb2tlPSIjMjAyODRjIiBzdHJva2Utd2lkdGg9IjIiIHN0cm9rZS1saW5lam9pbj0icm91bmQiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCI+PGcgdHJhbnNmb3JtPSJyb3RhdGUoMTAgMjcgMjYpIj48cmVjdCB4PSIxMiIgeT0iNSIgd2lkdGg9IjI3IiBoZWlnaHQ9IjQ0IiByeD0iNSIgZmlsbD0iIzQ0NGVlNiIvPjxyZWN0IHg9IjE1IiB5PSIzIiB3aWR0aD0iMjciIGhlaWdodD0iNDQiIHJ4PSI1IiBmaWxsPSIjZGJlMmZmIi8+PHBhdGggZD0iTTI1IDdIMzJNMjYgNDNIMzEiLz48cmVjdCB4PSIxOSIgeT0iMTQiIHdpZHRoPSIxOSIgaGVpZ2h0PSIxMiIgcng9IjIiIGZpbGw9IiM4ODljZmYiLz48cGF0aCBkPSJNMjAgMzFIMzZNMjAgMzZIMjkiLz48L2c+PC9zdmc+Cg==" alt="">Mobile app</button>
<button data-demo="2"><img src="data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgNTQgNTIiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyIgc3Ryb2tlPSIjMjAyODRjIiBzdHJva2Utd2lkdGg9IjIiIHN0cm9rZS1saW5lam9pbj0icm91bmQiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCI+PGcgdHJhbnNmb3JtPSJyb3RhdGUoLTUgMjcgMjYpIj48cmVjdCB4PSI1IiB5PSIxMCIgd2lkdGg9IjQzIiBoZWlnaHQ9IjMyIiByeD0iNCIgZmlsbD0iIzc3ZDdiYyIvPjxwYXRoIGQ9Ik01IDE5SDQ4VjM4UTQ4IDQyIDQ0IDQySDlRNSA0MiA1IDM4WiIgZmlsbD0iI2ZmZiIvPjxwYXRoIGQ9Ik0xMSAxNUgxMS4yTTE2IDE1SDE2LjJNMjEgMTVIMjEuMk0yOSAyNUg0Mk0yOSAzMEgzNSIvPjxwYXRoIGQ9Ik0xMSAyNEgyNFYzNkgxMVoiIGZpbGw9IiNhZmU4ZDciLz48cGF0aCBkPSJNMzUgMzJMNTEgMzlMNDUgNDFMNDIgNDlaIiBmaWxsPSIjZmZiZTYwIi8+PC9nPjwvc3ZnPgo=" alt="">Website redesign</button>
<button data-demo="3"><img src="data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA0OCA0OCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjMTcyNjRkIiBzdHJva2Utd2lkdGg9IjEuOSIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIj4KPGNpcmNsZSBjeD0iMjQiIGN5PSIyNCIgcj0iMjEiIGZpbGw9IiNlZGU5ZmYiIHN0cm9rZT0ibm9uZSIvPgo8ZyB0cmFuc2Zvcm09InJvdGF0ZSgtMTAgMjQgMjQpIj48cGF0aCBkPSJNNiAzNmgzNkwyNCAxNnoiIGZpbGw9IiNmZjk5NjciLz48cGF0aCBkPSJNMTAgMzV2N2gyOHYtN00xOCAzNXY2bTEyLTZ2NiIgZmlsbD0iI2ZmZiIvPjxwYXRoIGQ9Ik0xNyAzNWw3LTE5IDcgMTkiIGZpbGw9IndoaXRlIi8+PHBhdGggZD0iTTI0IDE2VjRsMTIgNC0xMiA0IiBmaWxsPSIjNjQ4YWZmIi8+PHBhdGggZD0iTTEwIDExdjdtLTMuNS0zLjVoN00zOCAxN3Y2bS0zLTNoNiIvPjwvZz48L3N2Zz4K" alt="">College fest</button>
<button data-demo="4"><svg viewBox="0 0 52 52" fill="none" aria-hidden="true" stroke="#17264d" stroke-linejoin="round" stroke-linecap="round" stroke-width="2">
<path d="M8 19h37v23q0 4-4 4H12q-4 0-4-4Z" fill="#ffb376"/>
<path d="M8 19 6 11 42 3l2 8Z" fill="#e4ecff"/><path d="m11 10 7 6 7-1-7-7m10-2 7 7 6-2-6-6" fill="#4469f3"/>
<path d="M8 19h37v7H8Z" fill="#edf3ff"/><path d="m14 19-4 7m12-7-4 7m13-7-4 7m13-7-4 7"/><path d="M22 30v12l11-6Z" fill="white"/></svg>Hinglish reel</button>
</div></div>
</section>
<section id="workspace" hidden>
<div class="row top"><div id="draftHead"><h1 tabindex="-1" id="resultTitle">Draft brief</h1></div>
<div class="actions"><button id="undo" disabled title="Undo the last change"><i data-icon="undo"></i>Undo</button><button id="saveApproval" hidden>Save version</button><button id="preview"><i data-icon="eye"></i>Preview &amp; export</button><button class="primary" id="copy"><i data-icon="copy"></i>Copy brief</button></div></div>
<div class="scopeStrip">
<div><strong>Before you quote</strong><span id="scopeCounts"></span></div>
<button id="scopeCheck">Check scope <span aria-hidden="true">→</span></button></div>
<div id="mobileNav"><button class="link" id="jumpReview">Review findings ↓</button><button class="link" id="jumpReply">Client replies ↓</button></div>
<div class="columns">
<aside>
<div class="paper source"><div class="row"><h2>Original request</h2><button id="revise" class="link">Edit request</button></div>
<blockquote id="quotation"></blockquote>
<p class="meta">Select text above to add a requirement. Use the quote icon beside any finding to see its source.</p>
<button id="selection"><i data-icon="plus"></i>Add selection</button></div>
<section class="paper inbox">
<div class="row"><h2><i data-icon="chat"></i> Client replies</h2><span class="total" id="nReplies">0</span></div>
<p class="meta">Paste a reply to compare changes before updating the brief.</p>
<button id="analyse"><i data-icon="plus"></i>Add client reply</button>
<button class="link" id="changes" hidden>View last changes</button>
<div id="messages"></div></section>
<div class="note"><i data-icon="help"></i><span>Review each line before sharing. Save versions to compare decisions on this device.</span></div>
</aside>
<div class="paper editor">
<nav id="tabs" aria-label="Draft sections"><button data-view="review">Review</button><button data-view="tasks">Checklist <span class="total" id="nTasks"></span></button><button data-view="questions">Questions <span class="total" id="nQuestions"></span></button></nav>
<div id="panel"></div>
</div>
</div>
</section>
<footer><i data-icon="lock"></i> <span>Local to this browser. Delete saved versions on shared devices.</span>
<div class="footlinks"><button class="link" id="checks">Run checks</button><button class="link" id="trialBtn">Usability trials</button><a target="_blank" rel="noopener noreferrer" href="https://github.com/sprakash2007/BriefReady/tree/round-3">Base source</a></div></footer>
</main>
<dialog id="modal" aria-labelledby="modalTitle"><div class="row"><h2 id="modalTitle"></h2><button aria-label="Close" id="close" class="icon"><i data-icon="x"></i></button></div><div id="content"></div></dialog>
<div id="toast" role="status"></div>

<!-- review.js -->
<script>
/* BriefReady: deterministic English review. Offsets always refer to the
   unmodified input, even when wording is normalised for a checklist item. */
const examples = [

  "Hi! We need a modern one-page site for our bakery ASAP. Please add our menu and a cake enquiry form. We'll send the photos. No online payments.",
  "We want a simple mobile app for our gym members to track workouts and see their progress. Start with Android. Maybe add push notifications and a leaderboard. Can we launch next month? Budget is ₹80,000.",
  "Please redesign our existing website. Keep the logo and current blog posts. Make it more professional and mobile-friendly. Add a portfolio and a contact form. We’ll provide the copy. No online store. Launch by 15 March 2027.",
  "We need a modern one-page website for our college fest ASAP. Add a registration form. Maybe include a photo gallery. No online payments. Our budget is ₹15,000.",
  "Instagram reel edit karna hai. Raw footage hum denge. Final cut 45 seconds ka chahiye. Captions shayad add karein. Background music nahi chahiye. Budget ₹8,000."
];
const catalog = [
  ["web", /\b(?:(?:single|one|two|three|four|five|six|seven|eight|nine|ten|\d+)[ -]pages? )?(?:(?:portfolio |restaurant |bakery |business )?web ?sites?|sites?|landing pages?|web pages?|home ?pages?|microsites?)\b/i, "website"],
  ["app", /\b(?:(?:android|ios|mobile|web|desktop|cross-platform|native) )?(?:app(?:lication)?s?)\b/i,"app"],
  ["store", /\b(?:online (?:store|shop)|e-?commerce(?: (?:store|site|website))?|webshop|shopping site)\b/i,"online store"],
  ["menu", /\b(?:digital |food |restaurant )?menus?\b/i,"menu"],
  ["form", /\b(?:(?:cake|appointment|order|customer|lead|event|job|feedback|booking|registration|newsletter|contact|enquiry|inquiry|request|signup|sign-up|application|quote|reservation|subscription|custom) ){0,3}(?:forms?|enquir(?:y|ies)|inquir(?:y|ies))\b/i,"form"],
  ["pay", /\b(?:(?:online|card|digital|stripe|upi|paypal|secure|credit card|integrated|in-app) )?(?:payments?(?: gateway| integration| system| processing| options?)?|checkout|pay online|pay by (?:card|cash|upi)|stripe|razorpay|paypal|upi)\b/i,"payments"],
  ["book", /\b(?:(?:online|table|appointment|slot|room|automatic|real-time|class|ticket) )?(?:bookings?(?: system| calendar| engine)?|reservations?|book (?:a |an )?(?:table|slots?|classes|appointments?|rooms?|rides?|tickets?))\b/i,"bookings"],
  ["flow", /\b(?:share notes|online ordering|whatsapp ordering|order online|post updates|order (?:food|products?|items?) online|place orders?|upload (?:pdfs?|images?|files?|photos?|documents?|videos?)|downloads?|track(?:ing)? (?:orders|expenses|habits|attendance|sales)|manage (?:orders|users|inventory)|send (?:emails?|messages?)|browse (?:products|items)|view (?:orders|products)|accept orders|sell (?:products|items) online|collect (?:leads|emails?)|register for (?:classes|events)|buy tickets)\b/i,"user action"],
  ["auth", /\b(?:(?:user|social|google|email|customer) )?(?:log[ -]?in(?: page)?|sign[ -]?(?:up|in)(?: page)?|user accounts?|authentication|registration)(?: (?:with|via|using) (?:google|email|phone|otp))?\b/i,"login"],
  ["push", /\b(?:(?:push|email|sms|whatsapp) )?(?:notifications?|alerts?|reminders?)\b/i,"notifications"],
  ["workouts", /\b(?:track(?:ing)? (?:their )?workouts?|workout (?:tracking|tracker|log))\b/i,"workout tracking"],
  ["progress", /\b(?:(?:see|track|show) (?:their )?progress|progress (?:tracking|charts?|reports?))\b/i,"progress tracking"],
  ["content", /\b(?:photos?|pictures?|images?|copy|content|text|footage|assets?|prices?|product details|descriptions?)\b/i,"content"],
  ["style", /\b(?:mobile[ -]friendly|responsive|dark mode|offline (?:access|support|mode)|multi[ -]?language|multilingual|accessible|accessibility)\b/i,"usability"],
  ["creative", /\b(?:(?:\d+|one|two|three|four|five|six|ten|instagram|social media|youtube|brand|company|promotional|promo|product|explainer|short|animated|editable|\d+[ -](?:second|minute)) ){0,4}(?:logos?|posters?|flyers?|brochures?|reels?|videos?|banners?|illustrations?|graphics?|slides?|presentations?|captions?|subtitles?|brand (?:kit|identity|guidelines)|animations?|thumbnails?|social (?:media )?posts?|instagram posts?|pitch deck|business cards?|infographics?|reports?|newsletters?|email campaigns?|articles?|mockups?|prototypes?)\b/i,"creative assets"],
  ["pageCount", /\b(?:extra|additional|one|two|three|four|five|six|seven|eight|nine|ten|\d+)[ -]pages?\b/i,"page count"],
  ["feature", /\b(?:(?:admin|user|customer|analytics|sales|live|product|image|photo|google|email|order|contact|social media|real-time|inventory|pricing|about|services?|testimonials?|faq|products?|home|contact us|about us|whatsapp) ){0,2}(?:qr[ -]code check[ -]?in|dashboards?|panels?|portals?|profiles?|pages?|catalogues?|catalogs?|maps?|chatbots?|chat|support chat|galler(?:y|ies)|grids?|calendars?|tracking|leaderboards?|shopping carts?|carts?|wishlists?|search(?: bar)?|filters?|portfolio|blog(?: posts?)?|faqs?|testimonials?|reviews?|product listings?|ratings?|analytics|seo|cms|integrations?|scheduling|whatsapp button|contact details|databases?|apis?|inventory management|spreadsheets?|bots?|export|csv export|pdf export|waitlist|pricing table|delivery|shipping|newsletter signup|social links?|address|opening hours|location|phone number)\b/i,"feature"]
];
const styleWords = /\b(basic|modern|professional|simple|clean|sleek|nice|beautiful|easy(?: to use)?|user[ -]friendly|attractive|premium|intuitive|engaging|cool|trendy|stylish|eye[ -]catching|elegant|creative|fresh|catchy|unique|high[ -]quality|minimal(?:ist)?|better|polished|interactive|stunning|amazing|smooth|appealing|visually appealing|classy|aesthetic|fancy|fun|bold|vibrant|like (?:uber|amazon|airbnb|instagram|apple|zomato))\b/ig;
const haste = /\b(asap|soon(?: as possible)?|as soon as possible|urgently?|quickly|right away|before long|at the earliest|next (?:week|month|quarter|year)|this (?:week|month|weekend)|in a (?:few|couple of) (?:days|weeks)|no rush|immediately|yesterday|(?:by |next |this |on )?(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)|by tomorrow|tomorrow|end of (?:the )?(?:week|month)|in a hurry)\b/i;
const uncertain = /\b(maybe|might|may|perhaps|possibl[ye]|potentially|optional(?:ly)?|unsure|not sure|not decided|not final|not certain|consider(?:ing)?|if possible|if feasible|if (?:the )?budget|would be nice|nice to have|nice-to-have|could|thinking (?:about|of)|ideally|later|eventually|can wait|defer(?:red)?|on hold|next phase|phase (?:two|2)|tbd|probably|undecided|open to|if needed|no rush|not urgent|whether|depending on|or)\b/i;
const denied = /\b(no(?! (?:rush|later|more than|less than|problem|need to rush))|without|exclude[ds]?|excluding|except|omit|skip|ignore|avoid|remove|never|do not|don['’]?t|doesn['’]?t|won['’]?t|not(?! (?:only|sure|urgent|decided|final|certain))|out of scope|leave\b.{0,60}\bout|isn['’]?t|can['’]?t)\b/i;
const dateRE = /\b(?:(?:\d{1,2}(?:st|nd|rd|th)?[ -])?(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may(?= \d|$|[,.])|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:tember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b(?:[ -]\d{1,2}(?:st|nd|rd|th)?\b)?(?:,? \d{4})?|\d{1,4}[-/.]\d{1,2}[-/.]\d{1,4}|(?:in|within) \d+ (?:days?|weeks?|months?))\b/i;
const moneyRE = /\bbudget(?: is| of| around| up to)?[ :]+\d[\d,.]*\s*(?:k\b)?|(?:[₹$£€]\s*|(?:rs\.?|inr|usd|eur|gbp)\s*)\d[\d,.]*\s*(?:k\b|lakh[s]?\b)?|\b\d[\d,.]*\s*(?:k\b|rupees|dollars|inr|usd|lakhs?)\b/i;
const ownerRE = /\b(?:(?:we|i|client|they|team|bakery|owner|you)(?:['’]ll| will| can| shall|['’]ve)? (?:also )?(?:be )?(?:have|provid\w*|suppl\w*|shar\w*|writ\w*|sen[dt]\w*|giv\w*|hand\w*)|provided by|supplied by|ready with)\b/i;
const firstUpper = s => s.charAt(0).toUpperCase()+s.slice(1);
// An explicit but invalid or incomplete date needs clarification, never a promise.
function validDate(value){
  const numbers=(value.match(/\d+/g)||[]).map(Number);
  if(/^(in|within) /i.test(value))return numbers[0]>0;
  const monthName=value.match(/jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec/i);
  let day,month,year;
  if(monthName){
    month=1+'jan feb mar apr may jun jul aug sep oct nov dec'.split(' ').indexOf(monthName[0].toLowerCase());
    [day,year]=numbers;
  }else if(numbers[0]>999)[year,month,day]=numbers;
  else {
    [day,month,year]=numbers;
    if(month>12&&day<=12)[day,month]=[month,day];
  }
  return month>=1&&month<=12&&day>=1&&day<=new Date(Date.UTC(year||2000,month,0)).getUTCDate();
}
function review(source) {
  const items=[], gaps=[], seen=new Set();
  function add(kind,text,quote,start,key='',q='',rank=4){
    if(!quote || source.slice(start,start+quote.length)!==quote) throw Error('Invalid source range');
    items.push({kind,text,quote,start,key,q,rank,done:false});
  }
  function gap(key,text,q,rank=4){
    if(!seen.has(key)){gaps.push({key,text,q,rank});seen.add(key)}
  }
  // Split at sentence edges and polarity changes, retaining the original indices.
  const cut=/(?<=\bchahiye|\bchahie|\bhai|\breel|\bvideo|\bkarna)\s+(?=(?:raw )?footage\s+(?:main|mai|hum|ham|aap|tum|we|i|you)\b)|,\s*(?:and\s+)?(?=(?:an? )?(?:menu|contact form|enquiry form|booking form|gallery|form)\b[^.;!?\n]{0,80}\bonly\b)|,\s*and\s+(?=an? (?:form|enquiry form|booking form|contact form|menu|gallery)\b)|(?<!background)(?<!no)(?<!maybe)(?<!add)(?<!include)(?<!skip)\s+(?=(?:captions?|subtitles?|(?:background )?music|voice[ -]?over)\s+(?:nahi|nhi|mat|optional|shayad|नहीं)\b)|\s+(?:and|aur)\s+(?=(?:we |i |hum |main |aap )?(?:will )?(?:provide|supply|share|send|footage|raw footage)\b)|\s+and\s+(?=(?:optional |no |maybe |add )?(?:captions?|subtitles?|background music)\b(?:.{0,16}\boptional\b|.{0,16}\bnahi\b))|\s+(?:aur|lekin|magar)\s+|,\s*(?=(?:final |raw |mujhe |ek |shayad |abhi |aap |hum |main |sirf |music |subtitles? |captions? |footage ))|\s+with\s+(?=(?:optional |no )?(?:captions?|subtitles?|background music)\b)|(?:[।]+|,\s*|\s+(?:lekin|magar|but)\s+)(?=(?:raw |final |background |optional |maybe |shayad |hum |main |we |no |add |include |the |online |aap |please ){0,4}(?:captions?|subtitles?|footage|music|runtime|duration|cut|video|reel|voiceover|login|payments?|gallery|photos?|budget|logo|कैप्शन|फुटेज|म्यूजिक)\b)|।|(?:,\s*|\s+(?:aur|lekin|magar)\s+)(?=(?:mujhe|hume|hum|aap|main|shayad|sirf|abhi|ek)\b)|(?<=\brequired)\s+and\s+|,\s*(?=(?:just|only)\b)|(?:,\s*|\s+(?:and|with|plus)\s+)(?=(?:[\w-]+ ){1,5}(?:optional|later|eventually|can wait|if possible|if feasible|would be nice|(?:is|are) (?:optional|excluded|not needed|not required))\b)|(?:[!?;\n]+|(?<!\bRs)[.](?=\s|$)|\s+\b(?:but|however|although|yet)\b\s+(?!not (?:now|in (?:the )?(?:first|initial) (?:version|release)))|(?:,\s*|\s+(?:and|with)\s+)(?=(?:would like to consider\b|might\b|consider\b|may\b|no\b|not\b|maybe\b|without\b|perhaps\b|possibly\b|we\b|i\b|please\b|add\b|include\b|exclude\b|need\b|must\b|keep\b|could\b|also\b|don['’]?t\b|do not\b|skip\b|avoid\b|later\b|optional\b|ideally\b|launch\b|budget\b|by \d))|\s+(?=(?:without|excluding|except|bina|बिना)(?:\s|$)))/ig;
  // Keep lists with a shared qualifier together so the first item never
  // becomes approved work just because the qualifier follows the second.
  const grouped=/\b(?:captions?|subtitles?|(?:background )?music|voice[ -]?over)(?:\s+(?:and|aur|or)\s+(?:captions?|subtitles?|(?:background )?music|voice[ -]?over)){1,3}\s+(?:(?:are|both|dono)\s+)*(?:optional|shayad|nahi|nhi|not needed|not required)\b/ig;
  const ranges=Array.from(source.matchAll(grouped),m=>[m.index,m.index+m[0].length]);
  // Preserve a shared negative qualifier across a list ending in "or".
  const excludedList=/\b(?:no|without|exclude|skip)\s+(?:(?:user login|login|sign-?up|(?:online )?payments?|calendar|gallery|music|voiceover|captions?)\s*,\s*){1,6}(?:(?:user login|login|sign-?up|(?:online )?payments?|calendar|gallery|music|voiceover|captions?)\s+)?or\s+(?:user login|login|sign-?up|(?:online )?payments?|calendar|gallery|music|voiceover|captions?)\b/gi;
  for(const m of source.matchAll(excludedList))ranges.push([m.index,m.index+m[0].length]);
  const breaks=Array.from(source.matchAll(cut)).filter(b=>!ranges.some(([start,end])=>start<b.index && b.index<end));
  let cursor=0;
  for(const end of [...breaks,{index:source.length,0:''}]){
    const raw=source.slice(cursor,end.index), clause=raw.trim().replace(/^[•*-]\s*/,'').replace(/,$/,'');
    const offset=cursor+raw.indexOf(clause);
    cursor=end.index+end[0].length;
    if(!clause||!/[\p{L}\p{N}]/u.test(clause)||/^(hi|hey|hello|thanks|thank you|regards|please|dear team)\b[ ,!]*$/i.test(clause)) continue;
    const say=(kind,text,key,q,rank)=>add(kind,text,clause,offset,key,q,rank);
    const neg=denied.test(clause)||/\b(?:nahi+n?|nhi|nahin|mat|bina)\b|बिना|नहीं|मत\s/i.test(clause);
    const unsure=/\b(?:shayad|shaayad|ho sake|agar|baad me[i]?n?|optional|maybe|possibly|if possible|might|later)\b|शायद|वैकल्पिक|हो सके/i.test(clause)||end[0].includes('?');
    // Classify the original clause directly. Never translate or re-index the evidence.
    const supply=/\b(?:footage|(?:raw|video) clips?)\b|फुटेज/i.test(clause);
    const client=/\b(?:hum|ham|main|mai|client|we|i|our team|(?:meri|hamari|humari) (?:taraf|side) se)\b|हम|मैं/i.test(clause);
    const editor=/\b(?:aap|tum|you|editor|(?:aapki|tumhari) (?:taraf|side) se)\b|आप/i.test(clause);
    const offers=/\b(?:provides?|sends?|shares?|supply|supplies|gives?|sources?|(?:meri|hamari|humari|aapki|tumhari) (?:taraf|side) se|milega|milegaa|dega|degi|bhej\w*|den\w*|deng\w*|du[nm]g\w*|doge|dega|degi|de do|de den\w*|hamari taraf)\b|देंगे|दूंगा|भेज/i.test(clause);
    // A source duration is not an output specification. Keep the full original
    // clause for highlighting even when only the target becomes a task.
    const conversion=clause.match(/\b(?:edit|trim|cut|turn|convert|reduce)\b.*?(\d+(?:\.\d+)?[ -]?(?:hours?|hrs?|minutes?|mins?|seconds?|secs?|s))\b.*?\b(?:into|to|down to)\s+(?:an? )?(\d+(?:\.\d+)?[ -]?(?:minutes?|mins?|seconds?|secs?|s))\b(?:\s+(?:long |short |instagram |youtube )*(video|reel|short|clip))?/i)
      ||clause.match(/\b(\d+(?:\.\d+)?[ -]?(?:hours?|hrs?|minutes?|mins?|seconds?|secs?|s))\s+(?:ka |ki |ke )?(?:raw )?(?:footage|video|clips?)\s+(?:ko|se)\s+(\d+(?:\.\d+)?[ -]?(?:minutes?|mins?|seconds?|secs?|s))\s+(?:ka |ki |ke )?(reel|video|short|clip)\b/i);
    // Also recognise "a 45 second reel from 15 minutes of raw footage".
    const from=clause.match(/\b(?:from|using|out of|based on)\s+(?:(?:my|the|our)\s+)?(\d+(?:\.\d+)?[ -]?(?:hours?|hrs?|minutes?|mins?|seconds?|secs?|s))\s+(?:of\s+)?(?:the |my |our )?(?:raw |source |video )?(?:footage|clips?|video)\b/i);
    if(from&&!neg){
      const goal=clause.slice(0,from.index),target=goal.match(/\b(reel|short|clip|video)\b/i);
      const duration=goal.match(/\b(?:(?:under|up to|at least|around|about)\s+)?\d+(?:\.\d+)?[ -]?(?:minutes?|mins?|seconds?|secs?|s)\b/i);
      if(target&&duration&&!/\b(?:deadline|within|deliver in)\b/i.test(goal)){
        say('fact','Source length · '+from[1],'sourceLength');
        say(unsure?'unclear':'fact','Final runtime · '+duration[0],'runtime',unsure?'What final duration should I use?':'',1);
        const kind=target[1].toLowerCase();
        const platform=goal.match(/\b(?:Instagram|TikTok|YouTube)\b/i);
        const action='Edit the '+(platform?platform[0]+' ':'')+kind;
        if(!items.some(i=>i.kind==='task'&&i.key===kind))say(unsure?'unclear':'task',action,kind,unsure?'Should I edit the '+kind+'?':'',1);
        continue;
      }
    }
    if(conversion && !neg){
      say('fact','Source length · '+conversion[1],'sourceLength');
      say(unsure?'unclear':'fact','Final runtime · '+conversion[2],'runtime',unsure?'What final duration should I use?':'',1);
      const target=(conversion[3]||'video').toLowerCase();
      if(!items.some(i=>i.kind==='task'&&i.key===target))say(unsure?'unclear':'task','Edit the '+target,target,unsure?'Should I edit the '+target+'?':'',1);
      continue;
    }
    const time=clause.match(/\b\d+(?:\.\d+)?(?:\s*(?:-|–|—|to)\s*\d+(?:\.\d+)?)?[ -]?(?:seconds?|secs?|s|minutes?|mins?|min)\b|\d+\s*(?:सेकंड|मिनट)/i);
    if(time && !neg && !unsure && /raw (?:footage|clips?)|source (?:footage|video)|\bof (?:video )?footage\b/i.test(clause) && !/final|runtime|deadline|delivery|within/i.test(clause)){
      say('fact','Source length · '+time[0],'sourceLength');
      if(!client && !editor&&!/\b(?:provided|sent|supplied|shared) by\b/i.test(clause))continue;
    }
    if(supply && !neg && !unsure && /\b(?:provided|sent|supplied|shared) by (?:us|me|the client)\b/i.test(clause)){
      say('fact','Client supplies the footage','footage');continue;
    }
    if(supply && !neg && !unsure && /\b(?:provided|sent|supplied|shared) by (?:you|(?:the )?editor)\b/i.test(clause)){
      say('fact','Editor sources the footage','footage');continue;
    }
    if(supply && (offers||client||editor||neg)){
      if(neg||/cannot/i.test(clause)||unsure||client===editor||!offers)say('unclear',clause,'footage','Who will supply the source footage?',1);
      else say('fact',client?'Client supplies the footage':'Editor sources the footage','footage');
      if(!/\bvideo(?! clips?)|reel|final cut/i.test(clause))continue;
    }
    if(/रील/.test(clause)&&!supply){
      if(time&&!neg)say(unsure?'unclear':'fact','Final runtime · '+time[0],'runtime',unsure?'What final duration should I use?':'',1);
      say(unsure?'unclear':neg?'out':'task',neg?'Reel':'Edit the reel','reel',unsure?'Should I edit the reel?':'',1);
      continue;
    }
    const earlierVideo=items.some(i=>i.kind==='task'&&/reel|video|short|clip/i.test(i.text));
    if(earlierVideo&&time&&!neg&&!supply&&!/deadline|deliver|within|source|raw|caption|music/i.test(clause)&&
       (/^(?:make it|keep it|it should be|final (?:video|reel)|final cut)\s+(?:should be |of )?\d/i.test(clause)||/^\d[\d.]*\s*(?:s|secs?|seconds?|min(?:ute)?s?)\s+(?:ka|ki|ke)\s+(?:bana\w*|rakh\w*|ho\w*|chahiye)/i.test(clause))){
      say(unsure?'unclear':'fact','Final runtime · '+time[0],'runtime',unsure?'What final duration should I use?':'',1);
      continue;
    }
    const bound=time && clause.slice(0,time.index).match(/\b(?:under|below|less than|no more than|up to|at most|at least|over|around|about)\s*$/i);
    if(bound && !supply && !/deadline|delivery|within|by tomorrow/i.test(clause) &&
       (/video|reel|runtime|final|cut|duration|length/i.test(clause)||/^(?:(?:keep it|make it|it should be)\s+)?(?:under|below|less than|no more than|up to|at most|at least|over|around|about)\b/i.test(clause)&&items.some(i=>i.kind==='task'&&/reel|video/i.test(i.text))) &&
       (!neg||/^no more than/i.test(bound[0]))){
      say(unsure?'unclear':'fact','Final runtime · '+bound[0]+time[0],'runtime',unsure?'What final running time should I use?':'',1);
      if(!/\b(?:reel|video)\b/i.test(clause))continue;
    }
    if(time && !bound && !neg && (/video|reel|final|duration|runtime|length|cut|लंबाई|वीडियो/i.test(clause)||clause===time[0]) && (!supply||/final/i.test(clause)) && !/delivery|within|deadline|raw footage/i.test(clause)){
      say(unsure?'unclear':'fact','Final runtime · '+time[0],'runtime',unsure?'What final running time should I use?':'',1);
      if(clause===time[0])continue;
      if(!/edit|create|make|build|produce|bana|chahiye.*(?:video|reel)/i.test(clause)&&/final cut|runtime|length|duration|final [0-9]/i.test(clause)&&!/captions?|music/i.test(clause))continue;
    }
    // Shared exclusions apply to every named asset, including "no music or voiceover".
    const assets=[['captions',/\b(?:captions?|subtitles?)\b|कैप्शन/i,'captions'],
      ['music',/\bmusic\b|म्यूजिक/i,'background music'],['voiceover',/\bvoice[ -]?over\b/i,'voice-over']]
      .filter(([,pattern])=>pattern.test(clause));
    if(assets.length>1 && !/video|reel|website|logo|poster|payment|login/i.test(clause)){
      for(const [key,,label] of assets){
        const sharedBan=neg&&(/^(?:no|without|skip|exclude|remove|avoid|do not include|don't add)\b/i.test(clause)||/\b(?:and|aur|or)\b.*\b(?:nahi|nhi|not needed|not required)\b/i.test(clause));
        if(unsure||neg&&!sharedBan||!neg&&/\bor\b/i.test(clause))
          say('unclear','Confirm whether to include '+label+'.',key,'Should I include '+label+'?',1);
        else say(sharedBan?'out':'task',sharedBan?firstUpper(label):'Add '+label,key);
      }
      continue;
    }
    if(/^(?:(?:please|add|include|no|skip|without|shayad|optional|maybe|english|hindi|haan|yes|do not|remove|the|background|avoid|also|abhi|sirf)\s*[, ]\s*)*(?:captions?|subtitles?|music|voice[ -]?over|कैप्शन|म्यूजिक)(?![a-z])/i.test(clause)&&!/(?:video|reel|website|logo|poster|payment|login)\b/i.test(clause)){
      const key=/caption|subtitle|कैप्शन/i.test(clause)?'captions':/voice/i.test(clause)?'voiceover':'music';
      const label=key==='captions'?'captions':key==='music'?'background music':'voice-over';
      if(unsure||(!neg&&uncertain.test(clause)))say('unclear','Confirm whether to include '+label+'.',key,'Should I include '+label+'?',1);
      else say(neg?'out':'task',neg?firstUpper(label):'Add '+label,key);
      continue;
    }
    if(/\b(?:we|i|client|they)\s+(?:will not|won['’]?t|cannot|can['’]?t|do not|don['’]?t)\s+(?:supply|provide|send|share)\b/i.test(clause)&&/\b(?:logo|photos?|menu|copy|text|images?|footage|content)\b/i.test(clause)){
      say('unclear',clause,'supply','Who will source the missing material and what budget should that include?',2);continue;
    }
    // "No login or payments" excludes both. A standalone choice remains open.
    const signal=clause.replace(/\bby may\b/ig,'').replace(/\bmay \d+|\d+(?:st|nd|rd|th)? may\b|\bno later than\b/ig,'');
    const direct=/^(?:please )?(?:can|could|would) you (?:please )?(?:build|make|design|create|develop|redesign)\b/i.test(clause);
    const tentative=/\b(?:shayad|shaayad|agar|baad mein?|ho sake)\b|शायद/i.test(clause)||/\bnot (?:now|in (?:the )?(?:first|initial) (?:version|release))\b/i.test(clause)||uncertain.test(direct?signal.replace(/^could you/i,''):neg?signal.replace(/\bor\b/ig,''):signal)||(end[0].includes('?')&&!direct);
    const owned=ownerRE.test(clause), money=clause.match(moneyRE), date=clause.match(dateRE);
    const vagueTime=clause.match(haste), looks=[...clause.matchAll(styleWords)];
    const perf=clause.match(/\b(fast(?:er)?|scalable|lightweight|secure|optimised|optimized|quick)\b/i);
    const amount=clause.match(/\b(affordable|cheap|low[ -]budget|reasonable|budget[ -]friendly|inexpensive|small budget|tight budget|flexible budget)\b/i);
    const quantity=clause.match(/\b(a few|several|some|a couple of|multiple|various|a handful of|a bunch of|lots of|short|etc)\b/i);
    const candidates=[];
    const performanceTarget=clause.match(/\b(?:load|respond|render|open)\b.{0,24}\b\d+(?:\.\d+)?\s*(?:ms|seconds?|secs?)\b/i);
    if(performanceTarget&&!neg&&!tentative)say('fact',clause,'constraint');
    const revision=clause.match(/\b(?:\d+|one|two|three|four|five|six) (?:rounds? of )?(?:revisions?|changes?|edits?)\b/i);
    if(revision&&!tentative&&!neg){
      say('fact',firstUpper(revision[0]),'revisions');
      if(!/\b(?:and|with|include|for|plus|by|website|app|video|logo)\b/i.test(clause))continue;
    }
    if(/\b(?:don['’]?t|do not|haven['’]?t|have not|hasn['’]?t|not yet)\s+(?:have|chosen|received|prepared|finished|got|selected|decided)\b/i.test(clause)&&/\b(?:photos?|copy|footage|design|images?|content|logo|brand assets?|menu)\b/i.test(clause)){
      say('unclear',clause,'supply','Regarding “'+clause+'”, who will provide the missing material and when?',3);continue;
    }
    if(!money&&/\bbudget\b/i.test(clause)&&!amount&&/\b(?:tbd|undecided|unknown|flexible|not|know|unsure|no|unconfirmed|open)\b/i.test(clause)&&!/\b(?:if|depending)\b/i.test(clause)){
      say('unclear',clause,'cost','What budget range should I use when quoting?',3);
      if(!/\b(?:app|website|site|logo|form)\b/i.test(clause))continue;
    }
    if(!date&&!vagueTime&&/\b(?:deadline|delivery date|launch date)\b/i.test(clause)&&/\b(?:tbd|undecided|unknown|flexible|no|not|fixed|unsure)\b/i.test(clause)){
      say('unclear',clause,'time','What exact date do you need the first version ready by?',2);
      if(!/\b(?:app|website|site|logo|form)\b/i.test(clause))continue;
    }
    if(/^(?:please )?(?:redesign|revamp|refresh) (?:it|this)$/i.test(clause)&&items.some(i=>/website|site|app/i.test(i.quote))){
      say('task',firstUpper(clause),'redesign');continue;
    }
    const recognised=clause.replace(/\bpayemnts\b/ig,'payments').replace(/\bcalender\b/ig,'calendar').replace(/\benqury\b/ig,'enquiry').replace(/\bboking\b/ig,'booking');
    for(const [tag,regex,label] of catalog){
      for(const m of recognised.matchAll(new RegExp(regex,'ig'))){

        if(/^delivery$/i.test(m[0])&&(date||vagueTime||/delivery (?:date|deadline|time)/i.test(clause)))continue;
        if(tag==='content'&&/^(?:text|copy) (?:me|us|the|this)/i.test(clause))continue;
        const key=/^(?:captions?|subtitles?)$/i.test(m[0])?'captions':tag==='pageCount'&&/extra|additional/i.test(m[0])?'morePages':tag==='auth'&&/\b(google|social|email|phone)\b/i.test(m[0])?'auth-'+m[0].match(/\b(google|social|email|phone)\b/i)[0].toLowerCase():tag==='web'&&/home ?page/i.test(m[0])?'homepage':['flow','creative','feature','style','content','form'].includes(tag)?m[0].toLowerCase().replace(/s$/,''):tag;
        candidates.push({tag,key,label,at:m.index,end:m.index+m[0].length,word:m[0]});
      }
    }
    // Prefer the complete phrase to overlapping words such as "photo" in "photo gallery".
    candidates.sort((a,b)=>b.word.length-a.word.length||a.at-b.at);
    const terms=[];
    for(const candidate of candidates){
      if(!terms.some(t=>candidate.at<t.end&&candidate.end>t.at))terms.push(candidate);
    }
    terms.sort((a,b)=>a.at-b.at);
    const isBudget=money && (!/\b(price per|costs? per|charge|sell for|priced at|per item)\b/i.test(clause));
    if(isBudget){
      const weak=tentative||neg;
      const exact=terms.length||date?'Budget · '+money[0].trim().replace(/^budget[: ]*/i,''):clause;
      say(weak?'unclear':'fact',exact,'budget',weak?'What spending limit should I use for this quote?':'',2);
    }
    if(date){
      const weak=tentative||neg||!validDate(date[0]);
      const exact=terms.length||isBudget?'Timing · '+date[0]:clause;
      say(weak?'unclear':'fact',exact,'deadline',weak?'Which exact delivery date should I plan for?':'',2);
    }
    function fuzzy(match,key,text,q,rank){
      if(match)add('unclear',text,match[0],offset+match.index,key,q,rank);
    }
    if(vagueTime&&!date) fuzzy(vagueTime,'time','“'+vagueTime[0]+'” leaves the delivery date open.','What exact date do you need the first version ready by?',2);
    if(looks.length&&!neg){
      const words=looks.map(m=>'“'+m[0]+'”').join(' and ');
      fuzzy(looks[0],'look',words+' '+(looks.length>1?'need':'needs')+' a reference.','Could you share an example of what you mean by '+words+' and tell me what you like about it?',4);
    }
    if(perf&&!neg)fuzzy(perf,'perf','“'+perf[0]+'” needs a measurable target.','What test would show that the result is '+perf[0]+' enough?',3);
    if(amount&&!money)fuzzy(amount,'cost','“'+amount[0]+'” gives no spending limit.','What budget range should I work within?',3);
    if(quantity&&!neg)fuzzy(quantity,'size','“'+quantity[0]+'” leaves the amount open.','How many items or how much material should I allow for in “'+clause+'”?',2);
    if(!tentative&&!neg&&/^(?:please )?(?:send|email|route|forward)\b.*(?:\bto\b|@)|^(?:ask for|collect|capture|fields?[: ])\b.*(?:name|phone|email|address)|^(?:accept |allow |support )?cash on delivery\b/i.test(clause)){
      say('fact',clause,'constraint');continue;
    }
    if(owned&&!tentative&&!neg&&!/\b(?:build|create|develop|need|want|make)\b/i.test(clause)){
      say('fact',firstUpper(clause),'owner');continue;
    }
    const pages=terms.find(t=>t.tag==='pageCount');
    const site=terms.find(t=>t.tag==='web');
    if(pages && site && pages.end<site.at && /^[a-z -]{1,40}$/i.test(clause.slice(pages.end,site.at)) && !/ and | with | for /i.test(clause.slice(pages.end,site.at))){
      site.word=clause.slice(pages.at,site.end);
      terms.splice(terms.indexOf(pages),1);
    }
    if(terms.length){
      if(terms.some(t=>t.tag==='web'||t.tag==='pageCount')&&/\b(?:about us|services|our work|contact us|home(?=,))\b/i.test(clause)&&!neg&&!tentative){
        const names=clause.match(/\b(?:home|menu|about(?: us)?|services|our work|contact us|contact(?! form))\b/ig);
        if(names)say('fact','Requested sections · '+names.join(', '),'sections');
      }
      for(const {tag,key,label,word} of terms){
        if((tag==='app'||tag==='web')&&/^(?:(?:the|our|this) )?(?:app|site|website) (?:should|must|needs to|has to|will)\b/i.test(clause)&&items.some(i=>i.key===tag&&i.kind==='task'))continue;
        if(tag==='pay'&&/^checkout$/i.test(word)&&/\b(?:paypal|stripe|razorpay|upi) for checkout/i.test(clause))continue;
        const mixed=tentative||/\b(if|unless|depends|can we|should we)\b/i.test(clause);
        if(mixed){
          say('unclear','Confirm whether to include '+word+'.',key,'Should I include '+word+' in the first version or leave it out?',1);
          continue;
        }
        if(neg){
          say('out',firstUpper(word),key);continue;
        }
        if(/\b(?:already have|(?:current|old|existing) (?:website|site|app) (?:has|includes|supports|uses)|current(?:ly)? (?:use|have)|existing (?:site|app) has|used to|we have|we run|we are|we sell)\b/i.test(clause)&&!/\b(?:want|need|build|create|add|redesign|change|must|include)\b/i.test(clause)){
          say('fact',clause,'context');break;
        }
        let action='Add '+word;
        if(tag==='pageCount')action='Build '+word.replace(/-page$/i,' pages');
        if(tag==='web'||tag==='app'||tag==='store'){
          let desc=word.toLowerCase();
          if(tag==='app'&&/ios|android/i.test(word))desc=word;
          const domain=clause.match(/\bfor (?:our |my |a |the )?[\w'-]+(?: [\w'-]+)?/i)?.[0]?.replace(/ (asap|soon|with|by|and|to|that)$/i,'');
          if(domain&&/\w+ \w+/.test(domain))desc+=' '+domain.replace(/^for (?:our|my) /i,'for the ');
          if(/for local gym members/i.test(clause))desc=desc.replace(/for local gym$/i,'for local gym members');
          const change=clause.match(/\b(redesign|revamp|refresh|update|rebuild|improve|fix)\b/i);
          action=(change?firstUpper(change[0].toLowerCase())+' the ':/^[aeiou]/i.test(desc)&&!/^one/i.test(desc)?'Build an ':'Build a ')+desc;
        }
        if(tag==='flow'&&!/ordering$/i.test(word))action=/^tracking /i.test(word)?'Let users track '+word.slice(9):/^downloads?/i.test(word)?'Enable downloads':'Let users '+word;
        if(tag==='menu')action='Display the '+word;
        if(tag==='style')action=/responsive|friendly|accessible/i.test(word)?'Make the layout '+word:'Support '+word;
        if(tag==='style'&&/offline support/i.test(word))action='Add offline support';
        if(tag==='creative')action='Create '+(/s$|^\d/i.test(word)?'':/^[aeiou]/i.test(word)?'an ':'a ')+word;
        if(tag==='creative'&&/video|reel/i.test(word)){
          const platform=clause.match(/\b(?:for|on) (?:Instagram|TikTok|YouTube|Facebook|LinkedIn)\b/i);
          if(/\bedit\b/i.test(clause))action='Edit '+(/^\d+ (?:videos|reels)/i.test(word)?'':/^[aeiou]/i.test(word)?'an ':'a ')+word;
          if(platform)action+=' '+platform[0];
        }
        if(tag==='form'||/^(?:photo gallery|image gallery|services page|portfolio|blog|dashboard|map|gallery|chatbot|leaderboard)$/i.test(word))action='Add '+(/^[aeiou]/i.test(word)?'an ':'a ')+word;
        if(key==='gallery'||key==='photo gallery'||key==='image gallery'){
          const amount=clause.match(/\b\d+\s+(?:photos?|images?|pictures?)\b/i);
          if(amount)action='Add a gallery with '+amount[0];
        }
        if(tag==='auth'&&/^(?:login|sign)/i.test(word))action='Support '+word;
        if(tag==='workouts'||tag==='progress')action='Let users '+word;
        if(tag==='workouts'&&/^workout /i.test(word))action='Let users track workouts';
        if(tag==='progress'&&/^progress /i.test(word))action='Show '+word;
        if(tag==='book'&&/^book classes/i.test(word))action='Let members book classes';
        if(tag==='book'&&/^book (?!classes)/i.test(word))action='Let customers '+word;
        if(tag==='form'&&/^(enquiries|inquiries)$/i.test(word))action='Accept '+word.toLowerCase();
        if(tag==='content'){
          const shoot=clause.match(/\b(shoot|take|photograph|deliver|retouch|edit)\s+((?:(?:\d+|one|two|three|four|five|ten|some|the|our)\s+)?(?:product |food |event |portrait |studio )?(?:photos?|pictures?|images?))\b/i);
          if(shoot&&/^(?:photos?|pictures?|images?)$/i.test(word)){
            say('task',firstUpper(shoot[1])+' '+shoot[2],key);continue;
          }
          if(/photos?|pictures?|images?/i.test(word)&&/\bgallery with \d+ /i.test(clause))continue;
          if(!/\b(?:show|include|display|create|write|add|update|use|keep|edit|upload|provide|need|want|supply)\b/i.test(clause)){say('fact',clause,'context');continue}
          action='Include '+word;
        }
        if(/\b(keep|retain|preserve)\b/i.test(clause))action='Keep the '+word;
        if(/\buse (?:the |our |my )?(?:existing|current)\b/i.test(clause))action='Use the existing '+word;
        if(/\b(?:only if|not only)\b/i.test(clause))action=clause;
        say('task',action,key);
      }
    }else if(!isBudget&&!date){
      if(/\bno (?:fixed )?budget\b/i.test(clause))say('unclear',clause,'cost','Is there a budget ceiling I should stay within?',3);
      else if(neg&&!tentative&&!amount&&!vagueTime)say('out',clause,'other');
      else if(/\b(android|ios|iphone|wordpress|webflow|figma|shopify|react|png|pdf|jpg|mp4|approv\w*|sign off|deadline is set|launch on)\b/i.test(clause)&&!tentative)say('fact',clause,'constraint');
      else if(!tentative&&!neg&&/^(?:please |we need (?:you to )?|i want (?:you to )?)?(?:build|make|develop|implement|design|create|add|include|write|record|edit|translate|print|deliver|support|integrate|connect|produce|install|update|fix|set up|allow|enable|send|show|let users)\b/i.test(clause)&&!looks.length&&!perf&&!amount&&!vagueTime)say('task',clause,'custom'+offset);
      else if(!looks.length&&!perf&&!amount&&!quantity&&!vagueTime&&!/^(?:hi|hello|thanks|best regards|thank you)\b/i.test(clause))say('unclear',clause,'check'+offset,'What should I deliver for “'+clause+'”?',3);
    }
  }
  // A feature mentioned with different intent must be resolved first.
  const groups=new Map();
  for(const item of items){
    if(['context','constraint','owner','other','look','time','perf','cost','size'].includes(item.key))continue;
    if(!groups.has(item.key))groups.set(item.key,[]);
    groups.get(item.key).push(item);
  }
  // A blanket ban on authentication also applies to a specific provider.
  const generic=groups.get('auth');
  if(generic?.some(i=>i.kind==='out')){
    for(const [key,list] of groups){
      if(key.startsWith('auth-')&&list.some(i=>i.kind==='task')){
        generic.push(...list);groups.delete(key);
      }
    }
    for(const i of generic)i.key='auth';
  }
  for(const [key,list] of groups){
    if(list.every(i=>i.kind==='out'||(i.kind==='unclear'&&/\b(?:later|future|phase 2|next version)\b/i.test(i.quote))))continue;
    const counts=new Set(list.map(i=>i.text.match(/\b(one|single|two|three|four|five|six|seven|eight|nine|ten|\d+)[ -]pages?\b/i)?.[1]?.toLowerCase()).filter(Boolean).map(v=>({single:1,one:1,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8,nine:9,ten:10})[v]||+v));
    if(counts.size>1||new Set(list.map(i=>i.kind)).size>1||(['budget','deadline','footage','runtime'].includes(key)&&new Set(list.map(i=>i.text)).size>1)){
      const term=({pay:'payments',book:'bookings',auth:'login',push:'notifications',web:'the website'})[key]||key;
      list.forEach((item,i)=>{
        item.choice={kind:item.kind,text:item.text};item.kind='unclear';item.text='Conflicting instructions · “'+item.quote+'”';
        item.q=i?'':'I found different instructions about '+term+'. Which should I follow?';item.rank=0;
      });
    }
  }
  const has=k=>items.some(i=>i.key===k), active=k=>items.some(i=>i.key===k&&i.kind==='task');
  const work=items.filter(i=>i.kind==='task').map(i=>i.text).join(' ');
  const app=active('app'),web=active('web')||active('store');
  if(!work)gap('scope','Main deliverable','What exactly should I deliver in the first version?',1);
  if(/\b(?:enquiry|inquiry|booking|reservation|order)\b/i.test(work)&&/form|enquiry|inquiry/i.test(work)&&!has('book')&&!/enquir(?:y|ies) only|call to confirm|manually confirm/i.test(source))
    gap('slot','Enquiry or reservation','Should the form reserve a slot immediately or just send you an enquiry to confirm?',0);
  if(active('book'))gap('capacity','Booking availability','How many bookings can you accept per slot, and what should happen when a slot is full?',1);
  if(/\b(?:forms?|enquir(?:y|ies)|inquir(?:y|ies))\b/i.test(work)){
    const recipient=/\b(?:send|email|route|forward|submit)\b[^\n.!?]{0,60}(?:@|\bto (?:me|us|the |our |my |[a-z]+@))|\S+@\S+\.\w+/i.test(source);
    const fields=/\b(?:name|phone|mobile number)\b.{0,45}\b(?:email|phone|address|date|number)\b|\bfields?[: ]+.{4,}/i.test(source);
    if(!fields||!recipient)gap('routing',fields?'Form recipient':recipient?'Form fields':'Form fields and recipient',
      fields?'Where should submissions go?':recipient?'Which details should the form collect?':'Which details should the form collect, and where should submissions go?',1);
  }
  if(app&&!/\b(android|ios|iphone|cross-platform|web app|desktop app)\b/i.test(source))gap('devices','Supported platforms','Should the first release support Android, iOS or both?',1);
  if((active('store')||active('online ordering')||active('order online'))&&!has('pay'))gap('order','Order flow','Should buyers pay online, place an enquiry or pay on collection?',1);
  if(active('pay')&&!/\b(stripe|paypal|razorpay|square)\b/i.test(work))gap('provider','Payment setup','Which payment methods and provider should checkout use?',2);
  if(/redesign|revamp|refresh/i.test(work))gap('migration','Existing pages and URLs','Which pages and links must survive the redesign, and which can change?',1);
  if(items.some(i=>i.kind==='task'&&i.key.startsWith('auth')))gap('roles','Sign-in method and access','How should users sign in, and do different roles need different access?',2);
  if(active('menu')&&!items.some(i=>i.key==='owner'&&/menu/i.test(i.text)))gap('menuText','Menu content','Who will provide the menu text and current prices?',3);
  if(web&&!has('sections')&&!/\b(?:one|single|two|three|four|five|six|seven|eight|nine|ten|\d+)[ -]pages?|\blanding page\b/i.test(source)&&!seen.has('migration'))gap('pages','Page count','Which pages should be included at launch?',2);
  if(/video|reel/i.test(work)){
    if(!has('runtime'))gap('runtime','Final runtime','How long should the finished video be?',1);
    gap('videoFormat','Video specifications',/instagram|youtube|tiktok|facebook|linkedin/i.test(source)?'What aspect ratio and file format do you need?':'Which platform, aspect ratio and file format should I edit for?',2);
  }
  if(/logo|poster|flyer|brochure|graphics|banner/i.test(work)&&!/png|pdf|svg|ai file/i.test(source))gap('format','Handover format','Which sizes, file formats and editable originals do you need?',2);
  if(!has('deadline')&&!has('time'))gap('deadline','Delivery date','When do you need the first version ready?',2);
  if(!has('budget')&&!has('cost'))gap('budget','Budget range','What budget range should I plan around?',3);
  if(!has('owner')&&!has('footage')&&!active('menu')&&work)gap('materials','Content ownership',/video|reel/i.test(work)?'Who will supply the source footage?':'What material will you supply, and what should I create?',4);
  if(!/approv\w*|sign[ -]?off|acceptance criteria/i.test(source))gap('accept','Final approval','Who will approve the work, and what must pass their final check?',5);
  const unique=[],identities=new Set();
  const priced=items.some(i=>i.kind==='fact'&&i.key==='budget');
  const dated=items.some(i=>i.kind==='fact'&&i.key==='deadline');
  for(const item of items){
    if((dated&&item.key==='time')||(priced&&item.key==='cost'))continue;
    const id=item.kind+'|'+item.text.toLowerCase();
    if(!identities.has(id)){unique.push(item);identities.add(id)}
  }
  return {source,items:unique,gaps:gaps.sort((a,b)=>a.rank-b.rank)};
}
if(typeof module!=='undefined')module.exports={examples,review,validDate,dateRE,moneyRE};

</script>

<!-- updates.js -->
<script>
/* Produce proposals independently of the UI. Never regenerate the original draft. */
const Updates=(()=>{
 const parse=typeof module==='undefined'?review:require('./review.js').review;
 const names={task:'Deliverable',fact:'Detail',out:'Excluded',unclear:'Unclear',gap:'Question'};
 const unify=k=>({time:'deadline',cost:'budget','photo gallery':'gallery','image gallery':'gallery',slotLimit:'capacity'})[k]||k;
 const clean=s=>s.trim().toLowerCase().replace(/[.!?]+$/,'');
 const open=d=>[...d.items.filter(i=>i.kind==='unclear'),...d.gaps].filter(i=>!i.hidden&&i.q&&!i.resolved).sort((a,b)=>(a.rank??4)-(b.rank??4));
 function snapshot(d){
   return [...d.items.filter(i=>i.text.trim()).map(i=>names[i.kind]+' · '+(i.done?'✓ ':'')+i.text),...open(d).map(i=>'Question · '+i.q)];
 }
 function compare(before,after){
   function difference(left,right){
     const counts=new Map();
     for(const t of right)counts.set(t,(counts.get(t)||0)+1);
     return left.filter(t=>{
       if(!counts.get(t))return true;
       counts.set(t,counts.get(t)-1);return false;
     });
   }
   return {minus:difference(before,after),plus:difference(after,before)};
 }
 function follow(d){
   const has=k=>d.items.some(i=>unify(i.key)===k&&i.kind!=='unclear');
   const active=k=>d.items.some(i=>i.kind==='task'&&unify(i.key)===k);
   const gap=(key,text,q,rank=2)=>{
     if(!d.gaps.some(i=>unify(i.key)===key)&&!has(key))d.gaps.push({key,text,q,rank});
   };
   if(active('book')&&!has('capacity'))gap('capacity','Booking availability','How many bookings can you accept per slot, and what should happen when a slot is full?',1);
   const work=d.items.filter(i=>i.kind==='task').map(i=>i.text).join(' ');
   if(!/\bforms?\b|enquir|inquir/i.test(work))d.gaps=d.gaps.filter(g=>g.edited||!['routing','slot'].includes(g.key));
   if(!/book|reserv/i.test(work))d.gaps=d.gaps.filter(g=>g.edited||!['capacity','slotLimit'].includes(g.key));
   if(active('pay')&&!d.items.some(i=>i.kind==='task'&&/stripe|paypal|razorpay|square/i.test(i.text)))gap('provider','Payment setup','Which payment methods and provider should checkout use?');
   d.gaps=d.gaps.filter(g=>!((g.key==='slot'&&has('book'))||(g.key==='provider'&&has('pay')&&!active('pay'))||(g.key==='order'&&has('pay'))||(g.key==='scope'&&d.items.some(i=>i.kind==='task'&&i.text.trim()))));
   return d;
 }
 function resolve(d,key,item){
   const index=d.items.findIndex(i=>i.key===key&&i.choice);
   if(index<0||!item.choice||item.key!==key)return d;
   d.items=d.items.filter(i=>i.key!==key||!i.choice);
   const next={...item,...item.choice,choice:null,done:false};
   if(next.kind!=='unclear')next.q='';
   else next.q='Should I include '+next.text.replace(/^Confirm whether to include /,'').replace(/\.$/,'')+'?';
   d.items.splice(index,0,next);
   return follow(d);
 }
 function candidates(s){
   let found=parse(s).items;
   const list=[];
   const fact=(key,text,quote,kind='fact')=>list.push({key,text,quote,kind});
   const manual=/\b(?:just email|enquiry only|email only|(?:call|manually|we['’]ll|i['’]ll|we will|i will).{0,38}confirm|confirm manually)\b/i.test(s);
   const reserve=/\b(?:that's their slot|that’s their slot|automatically (?:book|reserve)|(?:reserve|book|confirm) (?:the |a |their )?slot (?:immediately|automatically)|instant reservations?|reserve (?:a |the )?slot|(?:switch|change) (?:it |the enquiry form )?to (?:a )?reservation(?: form)?)\b/i.test(s)&&!/\b(no|not|never|don['’]?t)\b.{0,24}(?:book|reserv)/i.test(s);
   const contact=s.match(/[\w.+-]+@[\w.-]+\.[a-z]{2,}/i)?.[0];
   const fields=s.match(/\b(?:name|phone|email|number|preferred date|address)\b(?:\s*(?:,|and|&)\s*(?:and\s+)?(?:their |a )?(?:name|phone(?: number)?|email(?: address)?|number|preferred date|date|address))+/i)?.[0];
   if(reserve)fact('book','Reserve an available time slot immediately',s,'task');
   if(manual)fact('confirmation','Client will confirm requests manually',s);
   if(contact)fact('recipient','Send submissions to '+contact,contact);
   if(fields)fact('fields','Collect '+fields,fields);
   for(let i of found){
     const q=i.quote, key=unify(i.key);
     if(/^(yes|no|ok(?:ay)?|sure|thanks|please|sounds good)[.! ]*$/i.test(q))continue;
     if(/\b(?:max(?:imum)?|limit|up to|only|capacity|per (?:slot|class|hour))\b/i.test(q)&&/\d/.test(q)&&/\b(bookings?|people|attendees|seats?|orders?|per class|per slot|spots?)\b/i.test(q)&&!['budget','deadline'].includes(key)){
       fact('capacity',q,q);continue;
     }
     if(key==='owner'){fact('owner',q,q);continue}
     if(reserve&&(/reserve (?:a |the )?slot|(?:switch|change) .{0,30}reservation/i.test(q))&&!['deadline','budget'].includes(key))continue;
     if((reserve||manual)&&(/their slot|automatically (?:book|reserve)|confirm manually|call .{0,25}confirm|just email|enquiry only|manually confirm/i.test(q)||key==='deadline'&&i.key==='time'))continue;
     if((contact&&q.includes(contact)||fields&&q.includes(fields))&&!['budget','deadline'].includes(key))continue;
     if(/pay (?:when|on) (?:they |we )?(?:collect|collection|pickup|delivery)/i.test(q)){fact('collection','Payment on collection or delivery',q);continue}
     if(/^(?:check|custom)\d+/.test(key)&&/approv|sign off/i.test(q)){fact('accept',q,q);continue}
     if(/^(?:check|custom)\d+/.test(key)&&/android|ios|iphone/i.test(q)){fact('devices',q,q);continue}
     if(key==='constraint'&&/android|ios|iphone/i.test(q))i.key='devices';
     if(key==='constraint'&&/approv|sign off/i.test(q))i.key='accept';
     if(i.choice)i={...i,...i.choice,within:true};
     if(i.kind==='unclear'&&/^check/.test(key))i.key='note';
     list.push(i);
   }
   return list.filter((i,n)=>!list.slice(0,n).some(t=>t.kind===i.kind&&clean(t.text)===clean(i.text)));
 }
 function propose(d,s){
   const proposed=[];
   if(d.messages?.at(-1)===s)return proposed;
   for(const c of candidates(s)){
     const {text,kind,key,quote,q}=c,k=unify(key);
     const start=Number.isInteger(c.start)?c.start:s.indexOf(quote);
     const row={text,kind,key,quote,start,q,rank:c.rank??3};
     const same=i=>((unify(i.key)===k)||((k==='auth'&&kind==='out'&&i.key?.startsWith('auth-'))||(k?.startsWith('auth-')&&i.key==='auth'&&i.kind==='out'))||((k==='confirmation'&&i.key==='book'&&i.kind==='task')||(k==='book'&&kind==='task'&&i.key==='confirmation')))&&!['owner','other','constraint','context','note','size','look','perf','style','flow','creative'].includes(k)&&!/^custom|^check/.test(k);
     const existing=d.items.filter(same);
     if(k==='book' && kind==='task' && /Reserve an available time slot immediately/i.test(text)){
       existing.push(...d.items.filter(i=>i.kind==='task'&&/\b(?:enquiry|inquiry) form\b/i.test(i.text)&&!existing.includes(i)));
       if(existing.some(i=>/enquiry|inquiry/i.test(i.text)))row.text='Add a reservation form and reserve an available slot immediately';
     }
     if(k==='supply'){
       const subject=quote.match(/\b(?:logo|photos?|menu|copy|text|images?|footage|content)\b/i);
       if(subject)existing.push(...d.items.filter(i=>i.key==='owner'&&new RegExp(subject[0],'i').test(i.text)));
     }
     if(d.items.some(i=>clean(i.text)===clean(row.text)&&i.kind===kind)&&!c.within)continue;
     const removing=existing.filter(i=>i.kind==='unclear'||kind!=='unclear'||k==='supply');
     const answersSlot=i=>k==='book'&&i.kind==='task'&&/enquiry|inquiry/i.test(i.text)
       && d.gaps.some(g=>g.key==='slot'&&!g.hidden);
     const conflicts=c.within||removing.some(i=>i.choice||i.manual||i.edited||
       (i.kind!=='unclear'&&!answersSlot(i)));
     const filled=[];
     if(kind!=='unclear'){
       filled.push(k);
       if(key==='footage')filled.push('materials');
       if(key==='owner'){
         if(/menu|prices/i.test(text))filled.push('menuText');
         if(/text|copy|images?|photos?|logo|assets?|materials?|content|footage/i.test(text))filled.push('materials');
       }
       if(key==='confirmation'||key==='book')filled.push('slot');
       if(key==='confirmation')filled.push('capacity');
       if(key==='collection')filled.push('order');
       if(key==='book'&&kind==='out')filled.push('capacity');
       if(key==='pay')filled.push('order');
     }
     const gaps=d.gaps.filter(g=>filled.includes(unify(g.key)));
     proposed.push({row,removing,gaps,conflicts:!!conflicts||gaps.some(g=>g.edited),checked:!conflicts&&!gaps.some(g=>g.edited)&&kind!=='unclear',group:same(row)?k:''});
   }
   for(const p of proposed)if(p.group&&proposed.some(t=>p!==t&&p.group===t.group)){p.conflicts=true;p.checked=false}
   return proposed;
 }
 function merge(d,s,proposals){
   const selected=proposals.filter(p=>p.checked);
   const log=[...(d.messages||[]),s];
   if(!selected.length && d.messages?.at(-1)===s)return d;
   const next={...d,messages:log,items:d.items.filter(i=>!selected.some(p=>p.removing.includes(i))),
     gaps:d.gaps.filter(g=>!selected.some(p=>p.gaps.includes(g))).map(g=>({...g}))};
   if(!selected.length)return {...d,messages:log,diff:{minus:[],plus:[]}};
   const groups=new Set();
   for(const p of selected){
     if(p.group&&groups.has(p.group))throw Error('Select only one alternative for each conflict.');
     groups.add(p.group);
     next.items.push({...p.row,replyIndex:log.length-1,done:false});
   }
   const has=key=>next.items.some(i=>i.key===key&&i.kind==='fact');
   const route=next.gaps.find(g=>g.key==='routing');
   if(route&&!route.edited){
     const fields=has('fields')||route.text==='Form recipient',recipient=has('recipient')||route.text==='Form fields';
     if(fields&&recipient)next.gaps.splice(next.gaps.indexOf(route),1);
     else if(fields){route.text='Form recipient';route.q='Which email address should receive submissions?'}
     else if(recipient){route.text='Form fields';route.q='Which details should the form collect?'}
   }
   // Once a new duration is approved, keep a single authoritative runtime.
   if(selected.some(p=>p.row.key==='runtime'&&p.row.kind==='fact')){
     next.items=next.items.map(i=>i.kind==='task'&&!i.edited&&/video|reel/i.test(i.text)?
       {...i,text:i.text.replace(/\b\d+[ -](?:second|minute)s?\s+/ig,'')}:i);
   }
   follow(next);
   next.diff=compare(snapshot(d),snapshot(next));
   return next;
 }
 function compose(questions,tone){
   const lines={
     Friendly:['Hi! Thanks for sharing your idea. Could I check a few details before I send a quote?','Thanks! I’ll use your answers to put together a price and timeline.'],
     Concise:['Hi, could you confirm these points for the quote?','Thanks!'],
     Professional:['Hello, thank you for outlining the project. To prepare an accurate estimate, please clarify the following points.','Thank you for your time. I will use your answers to finalise the proposed scope and schedule.']
   }[tone];
   return [lines[0],questions,lines[1]].join('\n\n');
 }
 function markdown(d){
   const esc=s=>s.trim().replace(/([\\\x60*_{}\[\]<>#~|!])/g,'\\$1').replace(/\r?\n/g,'\n  ');
   const block=t=>t.split(/\r?\n/).map(x=>'> '+esc(x)).join('\n');
   const parts=['# Project brief','## Original request\n\n'+block(d.source)];
   const section=(name,rows)=>parts.push('## '+name+'\n\n'+(rows.join('\n')||'None listed.'));
   const lines=rows=>rows.filter(i=>i.text.trim()).map(i=>'- '+esc(i.text));
   section('Confirmed requirements',lines(d.items.filter(i=>['task','fact'].includes(i.kind))));
   section('Out of scope',lines(d.items.filter(i=>i.kind==='out')));
   section('Unclear wording',lines(d.items.filter(i=>i.kind==='unclear')));
   section('Missing decisions',lines(d.gaps.filter(i=>!i.hidden&&!i.onlyQuestion)));
   section('Deliverables checklist',d.items.filter(i=>i.kind==='task'&&i.text.trim()).map(i=>'- ['+(i.done?'x':' ')+'] '+esc(i.text)));
   section('Questions for the client',open(d).filter(i=>i.q.trim()).map((i,n)=>(n+1)+'. '+esc(i.q)));
   const replies=[...d.items.filter(i=>i.answer).map(i=>esc(i.question)+'\n\n'+block(i.answer)),...(d.messages||[]).map(block)];
   if(replies.length)section('Client replies · reference only, including proposals not accepted',replies.map(v=>v+'\n'));
   return parts.join('\n\n');
 }
 return {names,open,compare,snapshot,propose,merge,resolve,compose,markdown};
})();
if(typeof module!=='undefined')module.exports=Updates;

</script>

<!-- checks.js -->
<script>
/* Browser and command-line checks run against the same production code. */
function runChecks(){
 const {examples:demo,review:parse}=typeof module==='undefined'?{examples,review}:require('./review.js');
 const u=typeof module==='undefined'?Updates:require('./updates.js');
 const results=[];
 function test(group,name,fn){
   try{results.push({group,name,ok:!!fn()})}
   catch(e){results.push({group,name,ok:false,error:e.message})}
 }
 const has=(d,k,re)=>d.items.some(i=>i.kind===k&&re.test(i.text));
 for(const [name,re] of [['online payments',/payment/i],['login',/login/i],['a photo gallery',/gallery/i],['a menu',/menu/i],['a blog',/blog/i],['push notifications',/notifications/i],['a booking calendar',/booking/i],['a logo',/logo/i],['a registration form',/registration/i],['a search bar',/search/i],['a chatbot',/bot/i],['a shopping cart',/cart/i],['dark mode',/dark mode/i],['a dashboard',/dashboard/i],['a map',/map/i],['a portfolio',/portfolio/i]]){
   for(const [phrase,kind] of [['Include ','task'],['Maybe add ','unclear'],['Please skip ','out'],['We do not need ','out'],['We want ','task']]){
     const s=phrase+name+'.';
     test('Scope and exclusions',s,()=>{
       const d=parse(s);
       return has(d,kind,re)&&(kind==='task'||!has(d,'task',re))&&d.items.every(i=>s.slice(i.start,i.start+i.quote.length)===i.quote);
     });
   }
   test('Conflicts',name,()=>{
     const d=parse('Include '+name+'. Skip '+name+'.');
     const a=d.items.find(i=>i.choice?.kind==='out');
     if(!a||has(d,'task',re))return false;
     u.resolve(d,a.key,a);
     return has(d,'out',re)&&!has(d,'task',re)&&!d.items.some(i=>i.choice);
   });
 }
 const update=(d,s)=>u.merge(d,s,u.propose(d,s));
 const add=(name,fn)=>test('Client replies',name,fn);
 add('Menu text supplied separately',()=>!update(parse(demo[0]),"We'll also send the menu text.").gaps.some(g=>g.key==='menuText'));
 add('Keep manual checklist edits',()=>{
   const d=parse(demo[0]),i=d.items.find(i=>i.kind==='task');i.text='Edited item';i.done=true;i.edited=true;
   const n=update(d,'Launch by 13 April 2027.');
   return u.markdown(n).includes('- [x] Edited item')&&!n.items.some(i=>i.key==='time');
 });
 add('Manual confirmation needs a recipient',()=>update(parse(demo[0]),"Just email me their name, number and preferred date. I'll call to confirm.").gaps.some(i=>i.text==='Form recipient'));
 add('Instant reservation needs capacity',()=>update(parse(demo[0]),"Yes, if they pick Saturday at 4 pm, that's their slot.").gaps.some(i=>i.key==='capacity'));
 add('Keep confirmed gallery quantity',()=>has(update(parse(demo[3]),'Yes, include a gallery with 12 photos.'),'task',/gallery with 12 photos/));
 add('Pricing change requires approval',()=>u.propose(parse(demo[3]),'Budget ₹26,000.').some(p=>!p.checked&&p.conflicts));
 add('No silent reversal of exclusions',()=>!has(update(parse(demo[0]),'Add payments.'),'task',/payment/i));
 add('Contradictory reply stays pending',()=>u.propose(parse('Build a site.'),'Include payments. No payments.').filter(p=>p.conflicts&&!p.checked).length===2);
 add('Two replies preserve the first',()=>update(update(parse(demo[3]),'Launch by 12 April.'),'We will provide photos.').messages.length===2);
 add('Capacity and launch in one message',()=>{
   const d=update(parse('Mobile app to book classes. Maybe push notifications. Need it soon.'),'Yes, include push notifications. Target launch is May 25. Max 20 bookings per class.');
   return has(d,'task',/push/i)&&has(d,'fact',/20/)&&!u.open(d).some(i=>['capacity','time','deadline','push'].includes(i.key));
 });
 add('Closed questions appear in the comparison',()=>update(parse(demo[0]),'Budget ₹15,000.').diff.minus.some(x=>/budget/i.test(x)));
 add('Partial routing answer retains fields question',()=>update(parse('Build a contact form.'),'Send to info@example.org.').gaps.some(g=>g.text==='Form fields'));
 const cases=[
   ['College festival',demo[3],'task',/registration/],['Indian budget',demo[3],'fact',/15,000/],
   ['Video platform','Edit a 30-second video for Instagram.','task',/30-second video for Instagram/i],
   ['Video exclusion','No background music.','out',/music/],
   ['Site redesign','Redesign our 5-page dental clinic website.','task',/5-page dental clinic/],
   ['Invalid launch date','Launch by 31 April 2027.','unclear',/April/],
   ['Deadline','Launch by 10 June.','fact',/10 June/],
   ['Menu ownership',"We'll also send menu text.",'fact',/menu text/],
   ['App platform','Start with Android.','fact',/Android/],
   ['Unknown budget','Budget is flexible.','unclear',/budget/i],
   ['Existing content','We will supply the footage.','fact',/footage/],
   ['User request','Add a cake enquiry form.','task',/cake enquiry form/]
 ];
 for(const [label,s,kind,re] of cases)test('Project details',label,()=>has(parse(s),kind,re));
 const extra=(label,fn)=>test('Scope and language regressions',label,fn);
 const reel=parse('Mujhe 45 sec ki reel chahiye, footage aap provide karna, captions nahi chahiye, music optional hai.');
 const photo=parse('Shoot 25 product photos. We supply the products. Retouching optional. No video. Budget ₹7,500.');
 const cut=parse('Edit a 45 sec reel from 15 mins of footage. No music.');
 const find=(d,key,kind,term='')=>d.items.some(i=>i.key===key&&i.kind===kind&&i.text.includes(term));
 extra('Capture a duration before a raw footage clause with no comma',()=>find(parse('30 sec ki reel chahiye footage main bhejunga captions optional hain'),'runtime','fact','30 sec'));
 extra('Separate source duration and owner',()=>{const d=parse('I will provide 5 min of footage. Make a 30-second reel.');return find(d,'sourceLength','fact','5 min')&&find(d,'footage','fact','Client')});
 extra('A shared exclusion covers the whole list',()=>parse('No login, payments or calendar.').items.filter(i=>i.kind==='out').length===3);
 extra('Isolate the login exclusion from the requested form',()=>{const d=parse('Build a website, no login, a menu and a booking form only.');return find(d,'auth','out')&&find(d,'menu','task')&&find(d,'booking form','task')});
 extra('Ignore punctuation fragments',()=>parse('??? ... !!!').items.length===0);
 extra('Recognise enquiry and payment typos without rewriting the quote',()=>{
    const d=parse('Add enqury form. No payemnts.');
    return has(d,'task',/enquiry/i)&&has(d,'out',/payments/i)&&d.items.some(i=>i.quote==='No payemnts');
 });
 extra('Recognise booking calendar typos',()=>has(parse('Add a boking calender.'),'task',/booking calendar/i));
 extra('Limit a caption exclusion to captions',()=>find(reel,'reel','task')&&find(reel,'captions','out'));
 extra('Editor owns source material',()=>find(reel,'footage','fact','Editor'));
 extra('Optional music stays open',()=>find(reel,'music','unclear')&&!find(reel,'music','task'));
 extra('Duration before source length',()=>find(cut,'runtime','fact','45 sec')&&find(cut,'sourceLength','fact','15 mins'));
 extra('Footage is not a second deliverable',()=>cut.items.filter(i=>i.kind==='task').length===1&&find(cut,'reel','task'));
 extra('Hinglish source first',()=>find(parse('5 min footage ko 30 sec ki reel mein convert karna hai.'),'runtime','fact','30 sec'));
 extra('Short follow-up duration',()=>find(parse('Edit a reel. Make it 30 seconds.'),'runtime','fact','30 seconds'));
 extra('Photo shoot quantity stays in scope',()=>has(photo,'task',/25 product photos/));
 extra('Excluded video stays separate from photos',()=>find(photo,'video','out')&&!find(photo,'video','task'));
 extra('Social post count captured',()=>has(parse('Create a logo and 5 social posts.'),'task',/5 social posts/i));
 extra('Latest payment terms require approval',()=>u.propose(parse('Build a bakery website. No online payments.'),'Include online payments.').some(p=>p.conflicts&&!p.checked));
 extra('Two quoted budgets stay unresolved',()=>parse('Budget ₹15,000. Budget ₹25,000.').items.filter(i=>i.key==='budget'&&i.choice).length===2);
 extra('Repeated reply creates no extra decisions',()=>{
   const d=update(parse('Build a website.'),'Budget ₹15,000.');
   return u.propose(d,'Budget ₹15,000.').length===0;
 });
 return results;
}
if(typeof module!=='undefined'){
 module.exports=runChecks;
 if(require.main===module){
   const results=runChecks(),failed=results.filter(r=>!r.ok);
   console.log(results.length-failed.length+'/'+results.length+' project checks passed',failed);
   if(failed.length)process.exitCode=1;
 }
}

</script>

<!-- app.js -->
<script>
'use strict';
const $=id=>document.getElementById(id);
const icons={
 layers:'<path d="m3 7 9-4 9 4-9 4zM3 12l9 4 9-4M3 17l9 4 9-4"/>',
 undo:'<path d="M9 5L3 11l6 6M4 11h10a6 6 0 0 1 6 6v2"/>',
 download:'<path d="M12 3v12m-5-5 5 5 5-5M4 16v5h16v-5"/>',
 help:'<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 4 2c-1 .7-1.5 1-1.5 2.5M12 17h.01"/>',
 chat:'<path d="M5 4h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-9l-6 4v-4a2 2 0 0 1-1-2V6a2 2 0 0 1 2-2ZM7 9h10M7 13h6"/>',
 doc:'<path d="M14 3H5v18h14V8zM14 3v6h5M8 14l3 3 5-5"/>',
 copy:'<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M15 5V3H4v13h1"/>',
 lock:'<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3M12 14v3"/>',
 eye:'<path d="M2 12q10-15 20 0-10 15-20 0"/><circle cx="12" cy="12" r="3"/>',
 x:'<path d="M6 6l12 12M6 18 18 6"/>',plus:'<path d="M5 12h14M12 5v14"/>',
 quote:'<path d="M4 7h6v6c0 3-1 4-4 5m-2-11v6h6M14 7h6v6c0 3-1 4-4 5m-2-11v6h6"/>',
 check:'<path d="m5 12 4 4L19 6"/>',dash:'<path d="M5 12h14"/>',
 flag:'<path d="M5 21V4Q8 2 12 4T20 4V14Q17 16 12 14T5 14"/>',
 warn:'<path d="M12 6v7M12 17v.1"/><circle cx="12" cy="12" r="10"/>'
};
function icon(name){return '<svg aria-hidden="true" viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'+icons[name]+'</svg>'}
document.querySelectorAll('[data-icon]').forEach(i=>i.outerHTML=icon(i.dataset.icon));
function el(tag,cls='',txt=''){const n=document.createElement(tag);n.className=cls;n.textContent=txt;return n}
function button(label,fn,cls='',symbol=''){
  const b=el('button',cls,label);b.type='button';b.onclick=fn;
  if(symbol)b.insertAdjacentHTML('afterbegin',icon(symbol));return b;
}
function mini(label,symbol,fn){
  const b=button('',fn,'icon',symbol);b.title=label;b.setAttribute('aria-label',label);return b;
}
let state,view='review',timer,selected=null,dirty=false;
const input=$('request'),modal=$('modal');
const changes=[];
function checkpoint(){
  changes.push({snapshot:JSON.stringify(state),view});
  if(changes.length>20)changes.shift();
  $('undo').disabled=false;
}
function clearHistory(){changes.length=0;$('undo').disabled=true}
$('undo').onclick=()=>{
  const last=changes.pop();
  if(!last)return;
  state=JSON.parse(last.snapshot);selected=null;dirty=true;
  $('undo').disabled=!changes.length;
  source();render(last.view);toast('Change undone');
};
function toast(t){clearTimeout(timer);$('toast').textContent=t;timer=setTimeout(()=>$('toast').textContent='',3200)}
function dialog(title,...nodes){
  $('modalTitle').textContent=title;$('content').replaceChildren(...nodes);
  if(!modal.open)modal.showModal();modal.scrollTop=0;
}
$('close').onclick=()=>modal.close();
modal.onclick=e=>{if(e.target===modal&&e.clientX<modal.getBoundingClientRect().left)modal.close()};
$('help').onclick=()=>dialog('How it works',
 el('p','','Paste one short English or Hinglish request or choose an example. Generate a brief to review the original wording alongside the proposed scope.'),
 el('p','','Edit any line directly. Use the quote icon to check the evidence and the dropdown to change a label. Undo restores up to 20 recent changes. Only confirmed deliverables appear on the checklist. Check scope brings conflicts, optional requests and exclusions together before you quote.'),
 el('p','','In Questions, choose a tone and edit a message. Use Add client reply to review proposed changes. Conflicting changes require a choice. Use Preview & export for text or Markdown downloads. Nothing is sent to the client.'),
 el('p','meta','BriefReady uses local rules and can miss context. Check important details before sharing. Drafts recover on refresh when tab storage is available. Save a draft or label a version Approved, then use Versions to compare two copies. Version notes stay out of the client brief.'),
 button('Got it',()=>modal.close(),'primary'));
function count(){
  $('count').textContent=input.value.length.toLocaleString('en-US')+' / 5,000';$('clear').hidden=!input.value;
  $('error').textContent=input.value.length>5000?'Please shorten this request to 5,000 characters.':'';
}
input.oninput=count;
$('clear').onclick=()=>{input.value='';count();input.focus()};
input.onkeydown=e=>{if((e.ctrlKey||e.metaKey)&&e.key==='Enter')$('requestForm').requestSubmit()};
document.querySelectorAll('[data-demo]').forEach(b=>b.onclick=()=>{
  const use=()=>{modal.close();input.value=examples[b.dataset.demo];count();input.focus();input.scrollTop=0};
  if(input.value.trim()&&!examples.includes(input.value))confirmChange('Replace this request?', 'This example will replace the text in the request box.',use);
  else use();
});
function confirmChange(title,msg,run){dialog(title,el('p','',msg),button('Continue',()=>{modal.close();run()},'primary'),button('Cancel',()=>modal.close(),'link'))}
const back=button('Return to draft',()=>{input.value=state.source;$('requestForm').requestSubmit()},'link');
back.hidden=true;$('requestForm').prepend(back);
function showEntry(value){
  clearTimeout(timer);$('toast').textContent='';
  back.hidden=!state;
  input.value=value;count();$('workspace').hidden=true;$('entry').hidden=false;$('reset').hidden=true;
  window.scrollTo(0,0);input.focus({preventScroll:true});
}
$('reset').onclick=()=>confirmChange('Start a new request?','This clears the current draft. Save a version or use Preview & export to keep a copy first.',()=>{state=null;dirty=false;selected=null;clearHistory();$('quotation').replaceChildren();$('panel').replaceChildren();$('content').replaceChildren();showEntry('')});
$('revise').onclick=()=>showEntry(state.source);
$('requestForm').onsubmit=e=>{
  e.preventDefault();
  if(!input.value.trim()||input.value.length>5000||!/[a-z]{2}|[\u0900-\u097f]{2}/i.test(input.value)){
    $('error').textContent=input.value.length>5000?'Please shorten this request to 5,000 characters.':'Enter a project request in English or Hinglish, or choose an example.';input.focus();return;
  }
  const build=()=>{back.hidden=true;
    if(!state||input.value!==state.source){state=review(input.value);clearHistory();dirty=false;selected=null}
    $('entry').hidden=true;$('workspace').hidden=false;$('reset').hidden=false;
    source();render('review');window.scrollTo(0,0);$('resultTitle').focus({preventScroll:true});
  };
  if(dirty&&state&&input.value!==state.source)confirmChange('Rebuild the brief?','Changing the original request replaces your edits and checklist progress. Cancel to keep the previous draft.',build);
  else build();
};
$('jumpReview').onclick=()=>{
  $('tabs').querySelector('[aria-pressed=true]').focus({preventScroll:true});
  $('tabs').scrollIntoView({block:'start'});
};
$('jumpReply').onclick=()=>{
  $('analyse').focus({preventScroll:true});
  $('analyse').closest('section').scrollIntoView({block:'start'});
};
function source(record){
  selected=null;
  const box=$('quotation'),text=state.source;
  box.replaceChildren();
  if(record?.quote&&text.slice(record.start,record.start+record.quote.length)===record.quote){
    const mark=el('mark','',record.quote);
    box.append(text.slice(0,record.start),mark,text.slice(record.start+record.quote.length));mark.scrollIntoView({block:'nearest'});
  }else box.textContent=text;
}
document.addEventListener('selectionchange',()=>{
  const s=getSelection(),box=$('quotation');
  if(!s.rangeCount||s.isCollapsed||!box.contains(s.anchorNode)||!box.contains(s.focusNode))return;
  const r=s.getRangeAt(0),before=r.cloneRange();before.selectNodeContents(box);before.setEnd(r.startContainer,r.startOffset);
  selected={quote:r.toString(),start:before.toString().length};
});
$('selection').onclick=()=>{
  if(!selected?.quote.trim()||state.source.slice(selected.start,selected.start+selected.quote.length)!==selected.quote){toast('Highlight a phrase in the original request first.');return}
  checkpoint();const item={...selected,kind:'fact',text:selected.quote,manual:true};
  state.items.push(item);selected=null;dirty=true;render('review',item);
};
const types={task:'Deliverable',fact:'Detail',out:'Excluded',unclear:'Unclear'};
const tasks=()=>state.items.filter(i=>i.kind==='task');
// Link each scope decision to its current control, even if two quotes match.
const decisionNodes=new WeakMap();
function scopeGroups(){
  const conflicts=new Map(),pending=[],excluded=[];
  for(const item of state.items){
    if(item.choice){
      if(!conflicts.has(item.key))conflicts.set(item.key,[]);
      conflicts.get(item.key).push(item);
    }else if(item.kind==='unclear')pending.push(item);
    else if(item.kind==='out')excluded.push(item);
  }
  return {conflicts,pending,excluded};
}
function evidence(item){
  if(item.answer)return ['Recorded answer',item.answer];
  const reply=item.replyIndex!=null;
  const text=reply?state.messages?.[item.replyIndex]:state.source;
  if(item.quote&&text?.slice(item.start,item.start+item.quote.length)===item.quote)
    return [reply?'Client reply':'Original request',item.quote];
  if(reply&&text)return ['Client reply',item.quote&&text.includes(item.quote)?item.quote:text];
  return ['Manual entry','No linked client wording.'];
}
function locateDecision(item){
  modal.close();
  render('review');
  source(item.replyIndex==null?item:null);
  const node=decisionNodes.get(item);
  if(!node)return;
  const [label,words]=evidence(item),context=el('div','evidenceLine');
  context.append(el('strong','',label),words);
  node.before(context);
  node.classList.add('located');
  const control=item.choice?node:node.querySelector('select')||node.querySelector('textarea');
  control?.focus({preventScroll:true});
  context.scrollIntoView({block:'center'});
}
function finalScope(){
  const {conflicts,pending,excluded}=scopeGroups();
  const root=el('div');
  root.append(el('p','meta','Open a decision to check the exact wording or change its label.'));
  function section(title,count,empty){
    const box=el('section','scopeGroup');
    box.append(el('h3','',title+' · '+count));
    if(!count)box.append(el('p','meta',empty));
    root.append(box);return box;
  }
  function card(box,item){
    const row=el('div','scopeCard'),[label,words]=evidence(item);
    row.append(el('strong','',item.choice?types[item.choice.kind]+' · '+item.choice.text:item.text.trim()||'Empty line'),
      el('p','meta',label+' · '+words),button(item.choice?'Review conflict →':'Review decision →',()=>locateDecision(item),'link small'));
    box.append(row);
  }
  const group=section('Unresolved conflicts',conflicts.size,'No conflicting instructions detected.');
  for(const list of conflicts.values()){
    group.append(el('p','',list.find(i=>i.q)?.q||'Which instruction should apply?'));
    list.forEach(i=>card(group,i));
  }
  const maybe=section('Optional or unclear',pending.length,'No optional or unclear wording flagged.');
  pending.forEach(i=>card(maybe,i));
  const out=section('Exclusions',excluded.length,'No exclusions recorded. Check the client’s wording before quoting.');
  excluded.forEach(i=>card(out,i));
  const steps=el('div','scopeSteps');
  steps.append(button('Client questions ('+questions().filter(i=>i.q.trim()).length+')',()=>{
    modal.close();render('questions');$('tabs').scrollIntoView({block:'start'});
  },'link'),button('Preview & export',()=>$('preview').click(),'primary'));
  root.append(steps);dialog('Final scope check',root);
}
$('scopeCheck').onclick=finalScope;
function updateTotals(){
  const {conflicts,pending,excluded}=scopeGroups();
  $('scopeCounts').textContent=conflicts.size+' conflict'+(conflicts.size===1?'':'s')+' · '+pending.length+' to clarify · '+excluded.length+' excluded';
  $('nTasks').textContent=tasks().filter(i=>i.text.trim()).length;
  $('nQuestions').textContent=questions().filter(i=>i.q.trim()).length;
}
const questions=()=>Updates.open(state);
function resize(t){t.style.height='auto';t.style.height=(t.scrollHeight+2)+'px'}
function field(item,key,label){
  const t=el('textarea','line');t.rows=1;t.value=item[key]||'';t.setAttribute('aria-label',label);t.placeholder=label;
  let captured=false;
  t.onblur=()=>{captured=false};
  t.oninput=()=>{
    if(!captured){checkpoint();captured=true}
    item[key]=t.value;item.edited=true;dirty=true;resize(t);
    if(key==='text'&&item.kind==='task')syncGaps();
    updateTotals();updateProgress();
  };
  return t;
}
function syncGaps(){
  // Reconcile questions derived from a feature when its label changes.
  const tracked={
    slot:/enquir|inquir|booking form|reservation form|order form/i,
    routing:/\bforms?\b|enquir|inquir/i,provider:/pay|checkout|stripe|upi/i,
    capacity:/book|reserv/i,menuText:/menu/i,roles:/log[ -]?in|sign[ -]?(?:in|up)|authentication|account|registration/i,
    devices:/\bapp(?:s|lication)?\b/i,pages:/web|site|store|shop|commerce/i,order:/store|shop|online order|order online|commerce/i,
    migration:/redesign|revamp|refresh/i,runtime:/video|reel/i,videoFormat:/video|reel/i,format:/logo|poster|flyer|brochure|graphics|banner/i
  };
  const active=tasks().map(i=>i.text).join(' ').trim();
  for(const g of state.gaps){
    if(g.edited)continue;
    if(tracked[g.key])g.hidden=!tracked[g.key].test(active);
    if(g.key==='scope')g.hidden=!!active;
    if(g.key==='materials')g.hidden=!active;
  }
}
function changeKind(item,next){
  checkpoint();
  const previous=item.kind;
  item.kind=next;item.edited=true;item.done=false;dirty=true;
  if(next==='unclear'){
    item.resolved=false;
    if(!item.q)item.q='Could you clarify “'+item.text+'”?';
  }
  if(previous==='unclear'&&next!=='unclear'){
    const m=item.text.match(/^Confirm whether to include (.+)\.$/);
    if(m)item.text=next==='task'?'Include '+m[1]:firstUpper(m[1]);
  }else if(previous==='task'&&next==='out'){
    item.text=firstUpper(item.text.replace(/^(?:Add|Include)\s+/i,''));
  }
  syncGaps();render(view,item,false);
}
function remove(item){
  const list=state.items.includes(item)?state.items:state.gaps;
  if(item.choice){
    const others=list.filter(i=>i!==item&&i.key===item.key&&i.choice);
    if(others.length===1){
      const left=others[0];left.choice=null;left.q='Could you confirm “'+left.quote+'”?';left.text=left.quote;
    }else if(others.length&&!others.some(i=>i.q))others[0].q=item.q;
  }
  list.splice(list.indexOf(item),1);syncGaps();dirty=true;source();render(view);
}
function makeRow(item,mode,index){
  const line=el('div','finding'),isQ=mode==='questions',isTask=mode==='tasks';
  if(!item.choice)decisionNodes.set(item,line);
  if(isTask){
    const box=el('input');box.type='checkbox';box.checked=!!item.done;box.setAttribute('aria-label','Complete deliverable '+index);
    box.onchange=()=>{checkpoint();item.done=box.checked;item.edited=true;dirty=true;line.classList.toggle('done',item.done);updateProgress()};
    line.classList.toggle('done',!!item.done);line.append(box);
  }
  if(isQ)line.append(el('span','number',String(index)+'.'));
  const t=field(item,isQ?'q':'text',isQ?'Client question':isTask?'Checklist item':types[item.kind]||'Missing decision');
  line.append(t);
  if(mode==='review'&&item.kind&&!item.choice){
    const sel=el('select');sel.setAttribute('aria-label','Change classification for '+(item.text||'new finding').slice(0,70));
    Object.entries(types).forEach(([v,label])=>sel.add(new Option(label,v,false,v===item.kind)));
    sel.onchange=()=>changeKind(item,sel.value);
    line.append(sel);
  }
  if(isQ)line.append(button('Answer',()=>reply(item),'link small'));
  if(item.replyIndex!=null)line.append(mini('Show client reply','quote',()=>showMessage(item.replyIndex)));
  else if(item.quote)line.append(mini('Show original quote','quote',()=>source(item)));
  line.append(mini(isQ?'Remove question':'Remove line','x',()=>{
    checkpoint();if(isQ){item.resolved=true;dirty=true;render(view)}else remove(item);
  }));
  return line;
}
function reply(item){
  const a=el('textarea','answer');a.maxLength=5000;a.placeholder='Enter the client’s answer…';a.setAttribute('aria-label','Client answer');
  const sel=el('select');sel.setAttribute('aria-label','Save answer as');
  for(const kind of ['fact','task','out'])sel.add(new Option(types[kind],kind));
  dialog('Record an answer',el('p','',item.q),a,el('p','meta','Save the answer as a detail, a confirmed deliverable or an exclusion.'),sel,
    button('Save answer',()=>{
      const answer=a.value.trim();if(!answer){a.focus();return}
      checkpoint();if(state.gaps.includes(item))state.gaps.splice(state.gaps.indexOf(item),1);
      else state.items=state.items.filter(i=>i!==item&&!(item.choice&&i.choice&&i.key===item.key));
      if(item.key==='slot'&&/\b(book|reserve|booked|reservations?)\b/i.test(answer)&&!/\b(don['’]t|no|not|never|without)\b/i.test(answer)&&sel.value!=='out'){
        state.gaps.unshift({key:'slotLimit',text:'Booking capacity',q:'How many orders fit in each slot, and what should happen when it is full?',rank:1});
      }
      const added={kind:sel.value,text:answer,answer,question:item.q,key:item.key,edited:true};
      state.items.push(added);syncGaps();dirty=true;modal.close();render('review',added,false);
    },'primary'));
  a.focus();
}
function updateProgress(){
  const n=$('progress'),valid=tasks().filter(i=>i.text.trim());if(n)n.textContent=valid.filter(i=>i.done).length+' of '+valid.length+' complete';
}
function render(next,focus,editing=true){
  view=next;updateTotals();renderMessages();
  const panel=$('panel');panel.replaceChildren();
  document.querySelectorAll('[data-view]').forEach(b=>{b.setAttribute('aria-pressed',b.dataset.view===view);b.onclick=()=>{render(b.dataset.view);$('tabs').scrollIntoView({block:'nearest'})}});
  let target;
  function group(title,symbol,color,rows,kind,empty){
    const block=el('section','group '+color),head=el('div','row'),name=el('h3','',title);
    name.insertAdjacentHTML('afterbegin',icon(symbol));
    head.append(name,button('Add',()=>{
      checkpoint();const r={kind,text:'',manual:true};
      if(kind==='unclear'||!kind)r.q='';
      if(next==='questions'){r.q=' ';r.onlyQuestion=true;r.rank=6}
      (kind?state.items:state.gaps).push(r);dirty=true;render(next,r);
    },'link small','plus'));
    head.lastElementChild.setAttribute('aria-label','Add to '+title);block.append(head);
    if(!rows.length)block.append(el('p','meta',empty));
    rows.forEach((r,i)=>{
      const row=makeRow(r,view,i+1);block.append(row);
      if(r===focus)target=row;
      if(r.answer&&view==='review')block.append(el('div','meta answerLabel','Client reply · '+r.question));
      if(view==='review'&&r.manual&&(!r.kind||r.kind==='unclear')){
        const q=field(r,'q','Related client question');q.classList.add('related');block.append(q);
      }
    });
    panel.append(block);
  }
  if(view==='review'){
    panel.append(el('p','hint','Edit any line or change its label. Deliverables also appear in your checklist.'));
    showConflicts(panel);
    group('Confirmed requirements','check','green',state.items.filter(i=>['task','fact'].includes(i.kind)),'task','No confirmed work yet. Add a detail or ask the client to confirm the scope.');
    group('Out of scope','dash','grey',state.items.filter(i=>i.kind==='out'),'out','No explicit exclusions found.');
    group('Unclear wording','warn','amber',state.items.filter(i=>i.kind==='unclear'),'unclear','No unclear phrases detected. Check the source before quoting.');
    group('Missing decisions','flag','blue',state.gaps.filter(i=>!i.hidden&&!i.onlyQuestion),null,'No open decisions listed.');
    panel.append(button('View checklist',()=>{render('tasks');$('tabs').scrollIntoView({block:'start'})},'primary'));
  }else if(view==='tasks'){
    const p=el('p','hint');p.id='progress';panel.append(p);updateProgress();
    group('Deliverables','check','green',tasks(),'task','No confirmed deliverables yet. Add one here or change a label in Review.');
    panel.append(button('Copy checklist',()=>copyText(checklist(),'Checklist'),'primary','copy'));
  }else{
    panel.append(el('p','hint','Edit the questions, remove any you don’t need or record an answer to update the brief.'));
    group('Questions for the client','chat','blue',questions(),null,'No questions left.');
    panel.append(button('Copy questions',()=>copyText(questionText(),'Questions'),'primary','copy'),
      button('Preview client reply',composeReply,'link secondary','eye'));
  }
  const fields=[...panel.querySelectorAll('textarea')];
  const heights=fields.map(t=>t.scrollHeight+2);
  fields.forEach((t,n)=>t.style.height=heights[n]+'px');
  if(target){target.scrollIntoView({block:'nearest'});if(editing)target.querySelector('textarea').focus();else target.querySelector('select')?.focus()}
}
window.addEventListener('resize',()=>$('panel').querySelectorAll('textarea').forEach(resize));
const list=(arr)=>arr.filter(i=>i.text.trim()).map(i=>'- '+i.text.trim()).join('\n')||'None listed.';
const checklist=()=>tasks().filter(i=>i.text.trim()).map(i=>(i.done?'[x] ':'[ ] ')+i.text.trim()).join('\n');
const questionText=()=>questions().filter(i=>i.q.trim()).map((i,n)=>(n+1)+'. '+i.q.trim()).join('\n');
function brief(){
  const {source,items,gaps}=state;
  const blocks=['PROJECT BRIEF','Original request\n“'+source+'”','Confirmed requirements\n'+list(items.filter(i=>['task','fact'].includes(i.kind))),
    'Out of scope\n'+list(items.filter(i=>i.kind==='out')),'Unclear wording\n'+list(items.filter(i=>i.kind==='unclear')),
    'Missing decisions\n'+list(gaps.filter(i=>!i.hidden&&!i.onlyQuestion)),'Deliverables checklist\n'+(checklist()||'None confirmed.'),
    'Questions for the client\n'+(questionText()||'None listed.')];
  const replies=[...items.filter(i=>i.answer).map(i=>i.question+'\n“'+i.answer+'”'),...(state.messages||[]).map((s,n)=>'Reply '+(n+1)+'\n“'+s+'”')];
  if(replies.length)blocks.push('Client replies · reference only, including proposals not accepted\n'+replies.join('\n\n'));
  return blocks.join('\n\n');
}
function downloadText(text,filename){
  recordDownload(text,filename);
  const url=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}));
  const link=el('a');link.href=url;link.download=filename;
  document.body.append(link);link.click();link.remove();
  setTimeout(()=>URL.revokeObjectURL(url),15000);
}
function preview(text,title,fallback=false,name='brief'){
  const t=el('textarea','preview');t.value=text;t.readOnly=true;t.setAttribute('aria-label',title);
  dialog(title,el('p','meta',fallback?'Clipboard access is blocked. Select the text and use your device’s Copy command.':'Return to the draft to edit any section.'),t,
    button(fallback?'Select all':'Copy '+name,()=>fallback?t.select():copyText(text,name==='reply'?'Reply':'Brief'),'primary','copy'),
    button('Download .txt',()=>downloadText(text,'BriefReady-'+name+'.txt'),'link','download'));
  if(!fallback&&name==='brief'){
    const toggle=button('Markdown',()=>{
      const md=toggle.textContent==='Markdown';
      t.value=md?Updates.markdown(state):text;
      toggle.textContent=md?'Plain text':'Markdown';
      $('modalTitle').textContent=md?'Markdown brief':'Full brief';
      const copy=$('content').querySelector('.primary');
      copy.lastChild.textContent=md?'Copy Markdown':'Copy brief';
      copy.onclick=()=>copyText(t.value,'Brief');
      const download=toggle.previousElementSibling;
      download.lastChild.textContent=md?'Download .md':'Download .txt';
      download.onclick=()=>downloadText(t.value,'BriefReady-brief.'+(md?'md':'txt'));
    },'link');
    $('content').append(toggle);
  }
  if(fallback){t.focus();t.select()}
}
async function copyText(text,label){
  if(!text.trim()){toast('Add a line before copying.');return}
  try{await navigator.clipboard.writeText(text);toast(label+' copied');if(modal.open)modal.close()}
  catch{preview(text,'Copy manually',true,label.toLowerCase())}
}
$('preview').onclick=()=>preview(brief(),'Full brief');
$('copy').onclick=()=>copyText(brief(),'Brief');

function showMessage(n){
  dialog('Client reply '+(n+1),el('blockquote','',state.messages[n]),button('Close',()=>modal.close(),'primary'));
}
function renderMessages(){
  const messages=state.messages||[];
  $('nReplies').textContent=messages.length;
  $('messages').replaceChildren(...messages.map((s,n)=>button('Reply '+(n+1)+' · '+s,()=>showMessage(n),'message')));
  $('changes').hidden=!state.diff;
}
function changesView(diff){
  const box=el('div','diff');
  for(const [k,title] of [['minus','Before'],['plus','After']]){
    const part=el('section',k);
    part.append(el('h3','',title));
    if(!diff[k].length)part.append(el('p','meta',k==='minus'?'Nothing removed.':'Nothing added.'));
    for(const x of diff[k])part.append(el('p','',x));
    box.append(part);
  }
  return box;
}
$('changes').onclick=()=>dialog('Last reply changes',changesView(state.diff),button('Done',()=>modal.close(),'primary'));
function showConflicts(panel){
  const keys=new Set(state.items.filter(i=>i.choice).map(i=>i.key));
  for(const k of keys){
    const choices=state.items.filter(i=>i.key===k&&i.choice);
    const box=el('section','conflict');
    box.append(el('h3','','Resolve conflicting instructions'),el('p','meta','Choose one option or leave this open for the client.'));
    for(const i of choices){
      const b=button(types[i.choice.kind]+' · '+i.choice.text,()=>{
        checkpoint();Updates.resolve(state,k,i);dirty=true;syncGaps();source();render('review');toast('Decision recorded. Undo is available.');
      },'option');
      decisionNodes.set(i,b);box.append(b);
    }
    panel.append(box);
  }
}
function composeReply(){
  const qs=questionText();
  if(!qs)return toast('Add a question first.');
  const chooser=el('div','tones'),t=el('textarea','preview');
  t.setAttribute('aria-label','Editable client reply');
  const drafts={};let current;
  function choose(tone){
    if(current)drafts[current]=t.value;
    current=tone;t.value=drafts[tone]??Updates.compose(qs,tone);
    for(const b of chooser.children)b.setAttribute('aria-pressed',b.textContent===tone);
  }
  for(const tone of ['Friendly','Concise','Professional'])chooser.append(button(tone,()=>choose(tone)));
  choose('Friendly');
  dialog('Client reply',el('p','meta','Choose a tone, then edit the message before copying. Nothing is sent.'),chooser,t,
    button('Copy reply',()=>copyText(t.value,'Reply'),'primary','copy'),
    button('Download .txt',()=>downloadText(t.value,'BriefReady-reply.txt'),'link','download'));
}
function incoming(initial=''){
  const t=el('textarea','answer');t.value=initial;t.setAttribute('aria-label','Incoming client reply');
  t.placeholder='Paste the client’s message here…';
  const samples=[
    ["Just email me their name, number and preferred date. I'll check my orders and call them to confirm. We'll also send the menu text.", "Yes, if they pick Saturday at 4 pm, that's their slot. They can pay when they collect the cake."],
    ["Yes, include push notifications. No leaderboard. Launch by 25 May 2027."],
    ["Send submissions to info@example.org. Budget is ₹45,000. No portfolio."],
    ["Yes, include a gallery with 12 photos from last year’s fest. Launch by 10 June 2027. Increase our budget to ₹20,000."],
    ["Captions add kar do. Final cut 30 seconds ka rakho."]
  ][examples.indexOf(state.source)]||[];
  const demo=el('div','try');
  samples.forEach((v,n)=>demo.append(button(samples.length===1?'Try a sample reply':n?'Try instant booking':'Try manual confirmation',()=>{t.value=v;t.focus()},'link small')));
  const err=el('p','error');err.setAttribute('role','alert');
  dialog('Add client reply',el('p','meta','Paste one message in English or Hinglish. You’ll review each change before applying it.'),t,demo,err,
    button('Review changes',()=>{
      const s=t.value.trim();
      if(!s||!/[a-z0-9\u0900-\u097f]/i.test(s)||t.value.length>5000){err.textContent='Enter a meaningful reply of up to 5,000 characters.';t.focus();return}
      proposalsView(s);
    },'primary'));
  t.focus();
}
$('analyse').onclick=()=>incoming();
function proposalsView(s){
  const ps=Updates.propose(state,s),box=el('div','proposals'),diff=el('div'),controls=[];
  const apply=button('Apply changes',()=>{
    if(!modal.open||apply.disabled)return;
    apply.disabled=true;
    const updated=Updates.merge(state,s,ps);
    if(updated===state){modal.close();toast('Reply already saved');return}
    checkpoint();state=updated;dirty=true;modal.close();source();render('review');toast('Reply saved. Undo restores the previous draft.');
  },'primary');
  function update(){
    controls.forEach(([p,c])=>c.checked=p.checked);
    const next=Updates.merge(state,s,ps);
    diff.replaceChildren(changesView(next.diff));
    apply.textContent=ps.some(p=>p.checked)?'Apply changes':'Save reply only';
  }
  for(const p of ps){
    const label=el('label','proposal'+(p.conflicts?' warning':''));
    const check=el('input');check.type='checkbox';controls.push([p,check]);
    const inner=el('div','');
    inner.append(el('span','tag',(p.conflicts?'Conflict · ':p.row.kind==='unclear'?'Check wording · ':'')+types[p.row.kind]),el('div','',p.row.text));
    if(p.removing.length)inner.append(el('p','meta','Replaces '+p.removing.map(i=>'“'+i.text+'”').join(' and ')));
    check.onchange=()=>{
      if(check.checked&&p.group)for(const alt of ps)if(alt.group===p.group)alt.checked=false;
      p.checked=check.checked;update();
    };
    label.append(check,inner);box.append(label);
  }
  if(state.messages?.at(-1)===s){
    dialog('Reply already saved',el('p','','The last reply is identical. Your brief and history are unchanged.'),
      button('Done',()=>modal.close(),'primary'),button('Edit reply',()=>incoming(s),'link'));
    return;
  }
  if(!ps.length)box.append(el('p','meta','No new decisions recognised. Save the message for reference, then edit the brief or answer a question directly.'));
  update();
  dialog('Review changes',el('blockquote','',s),el('p','meta','Only checked changes affect the brief. Conflicts start unchecked. The full reply is kept for reference.'),box,diff,apply,button('Edit reply',()=>incoming(s),'link'));
}
$('checks').onclick=()=>{
  const results=runChecks(),failed=results.filter(r=>!r.ok);
  const panel=el('div','checks');
  for(const group of new Set(results.map(r=>r.group))){
    const rows=results.filter(r=>r.group===group),count=rows.filter(r=>r.ok).length;
    const fold=el('details');fold.open=count!==rows.length;
    fold.append(el('summary','',group+' · '+count+'/'+rows.length));
    for(const r of rows)fold.append(el('p',r.ok?'meta':'error',(r.ok?'✓ ':'× ')+r.name));
    panel.append(fold);
  }
  dialog('BriefReady checks',el('h3',failed.length?'error':'success',(results.length-failed.length)+' of '+results.length+' passed'),el('p','meta','These tests run locally on sample requests. Your current brief is unchanged.'),panel,button('Run again',()=>$('checks').click(),'primary'));
};

// Session recovery and explicitly approved local copies have separate lifetimes.
const draftKey='briefready.r3.draft', prefix='briefready.r3.approved.';
function validDraft(d){
  const string=x=>typeof x==='string';
  return d && string(d.source)&&d.source.trim()&&d.source.length<=5000 &&
    Array.isArray(d.items)&&Array.isArray(d.gaps)&&
    d.items.every(i=>i&&['fact','task','out','unclear'].includes(i.kind)&&string(i.text)&&(i.q==null||string(i.q))&&
      (i.quote==null||string(i.quote))&&(i.key==null||string(i.key))&&(i.answer==null||string(i.answer))&&
      (i.replyIndex==null||Number.isInteger(i.replyIndex)&&string(d.messages?.[i.replyIndex]))&&
      (!i.choice||i.kind==='unclear'&&string(i.key)&&['fact','task','out','unclear'].includes(i.choice.kind)&&string(i.choice.text)))&&
    d.gaps.every(i=>i&&string(i.text)&&(!i.q||string(i.q)))&&
    (!d.messages||Array.isArray(d.messages)&&d.messages.every(string))&&
    (!d.diff||[d.diff.plus,d.diff.minus].every(x=>Array.isArray(x)&&x.every(string)));
}
function loadVersions(){
  const rows=[];
  let skipped=0;
  for(const key of Object.keys(localStorage).filter(k=>k.startsWith(prefix))){
    try{
      const raw=localStorage.getItem(key),r=JSON.parse(raw);
      if(!validDraft(r.draft)||typeof r.name!=='string'||!Number.isFinite(r.time)||!Number.isFinite(new Date(r.time).getTime()))throw Error();
      Updates.markdown(r.draft);
      if(r.approved!==undefined&&typeof r.approved!=='boolean'||r.note!==undefined&&typeof r.note!=='string')throw Error();
      rows.push({...r,key,raw,approved:r.approved??true,note:r.note??''});
    }catch{skipped++}
  }
  return {rows:rows.sort((a,b)=>b.time-a.time),skipped};
}
function recover(saved){
  try{
    const data=saved||JSON.parse(sessionStorage.getItem(draftKey));
    if(!data)return;
    if(data.draft){
      if(!validDraft(data.draft))throw Error();
      Updates.markdown(data.draft);
      state=data.draft;dirty=true;input.value=state.source;
      $('entry').hidden=true;$('workspace').hidden=false;$('reset').hidden=false;
      source();render(['questions','tasks'].includes(data.view)?data.view:'review');
    }
    if(typeof data.entry==='string')showEntry(data.entry);
  }catch{
    state=null;clearHistory();showEntry('');toast('Could not recover the draft. Check Versions for saved copies.');
  }
}
function remember(){
  const entry=$('entry').hidden?null:input.value;
  const tooLong=entry!==null && entry.length>5000;
  $('saveApproval').hidden=entry!==null||!!trial;
  const target=entry===null?$('draftHead'):document.querySelector('.inputStatus');
  if($('recovery').parentNode!==target)target.append($('recovery'));
  try{
    if(tooLong){
      // Do not persist arbitrarily large pastes or discard the previous valid draft.
      $('recovery').textContent='This long request won’t be saved. Shorten it before refreshing.';
      return;
    }
    const data={draft:state,view,entry};
    if(trial)sessionStorage.setItem(trialKey,JSON.stringify({info:trial,data}));
    else if(!state&&!entry)sessionStorage.removeItem(draftKey);
    else sessionStorage.setItem(draftKey,JSON.stringify(data));
    $('recovery').textContent=location.protocol==='file:'
      ?'Local file · Storage may reset. Download your brief before refreshing.'
      :state||entry?'Draft saved in this tab':'Drafts recover on refresh in this tab';
  }catch{
    $('recovery').textContent='Recovery unavailable. Download before refreshing.';
    return false;
  }
  return true;
}
function updateVersionCount(){
  const n=$('versionCount');
  try{
    n.textContent=String(loadVersions().rows.length);n.hidden=false;
  }catch{n.hidden=true}
}
window.addEventListener('storage',event=>{
  if(!event.key||event.key.startsWith(prefix))updateVersionCount();
});
function control(label,node){
  const root=el('label','control',label);
  root.append(node);return root;
}
function dropdown(values){
  const picker=el('select');
  for(const [value,text] of values)picker.add(new Option(text,value));
  return picker;
}
function writeChecked(key,data){
  const raw=JSON.stringify(data);
  localStorage.setItem(key,raw);
  if(localStorage.getItem(key)!==raw)throw Error('Storage unavailable');
}
function versionStatus(r){return r.approved?'Approved':'Draft'}
function statusBadge(r){return el('span','status'+(r.approved?' approved':''),versionStatus(r))}
function saveVersion(){
  if(!state||trial)return;
  const name=el('input','versionField'),err=el('p','error'),note=el('textarea');
  name.maxLength=60;name.placeholder='e.g. Bakery · enquiry';
  const status=dropdown([['draft','Draft'],['approved','Approved']]);
  note.maxLength=300;note.rows=2;note.placeholder='What changed, or who confirmed it?';
  err.setAttribute('role','alert');
  const save=button('Save draft version',()=>{
    const label=name.value.trim();
    if(!modal.open||save.disabled)return;
    if(!state.items.some(i=>i.text.trim())&&!state.gaps.some(i=>i.q?.trim())){
      err.textContent='Add a finding or a question before saving.';return;
    }
    if(!label){err.textContent='Enter a version name.';name.focus();return}
    const key=prefix+label.toLowerCase();
    const data={name:label,time:Date.now(),draft:state,approved:status.value==='approved',note:note.value.trim()};
    try{
      if(localStorage.getItem(key)!==null){err.textContent='That name is already saved. Choose another.';return}
      writeChecked(key,data);
    }catch{err.textContent='Could not save. Browser storage is blocked or full. Download the brief from Preview.';return}
    save.disabled=true;modal.close();updateVersionCount();toast(versionStatus(data)+' saved · '+label);
  },'primary');
  status.onchange=()=>save.textContent='Save '+status.value+' version';
  name.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();save.click()}};
  const hint=el('p','meta','Approval is a label you set. People using this browser can read saved versions. Notes stay out of the client brief.');
  dialog('Save version',control('Version name',name),control('Status',status),control('Version note (optional)',note),hint,err,save);
  name.focus();
}
function compareVersions(a,b){
  if(!a||!b||a.key===b.key)return;
  function lines(d){
    return ['Request · '+d.source,...Updates.snapshot(d),
      ...d.gaps.filter(g=>!g.hidden&&!g.onlyQuestion).map(g=>'Missing · '+g.text),
      ...d.items.filter(i=>i.answer).map(i=>'Answer · '+i.question+' → '+i.answer)];
  }
  const diff=Updates.compare(lines(a.draft),lines(b.draft));
  const current=new Set(Updates.snapshot(b.draft));
  const kept=Updates.snapshot(a.draft).filter(t=>/^(Detail|Excluded) · /.test(t)&&current.has(t));
  const history=Updates.compare(a.draft.messages||[],b.draft.messages||[]);
  const noteChoice=el('label','proposal'),includeNote=el('input');
  includeNote.type='checkbox';includeNote.id='includeNote';
  noteChoice.append(includeNote,el('span','','Include version notes in the change log'));
  noteChoice.hidden=!a.note&&!b.note;
  const stamp=r=>[r.name+' · '+versionStatus(r),'Saved '+new Date(r.time).toISOString(),...(r.note&&includeNote.checked?['Note · '+r.note]:[])];
  const block=(rows,empty='No changes.')=>rows.length?rows.map(x=>'    '+x.replace(/\r\n?|\n/g,'\n    ')).join('\n'):empty;
  const summary=diff.plus.length+' added · '+diff.minus.length+' removed · '+kept.length+' details or exclusions retained';
  const buildLog=()=>['# BriefReady change log',summary,'## From',block(stamp(a)),'## To',block(stamp(b)),
    '## Unchanged details and exclusions',block(kept,'None retained.'),
    '## Removed',block(diff.minus),'## Added',block(diff.plus),
    '## Reply history (reference only)','Messages may include rejected proposals. Check the scope above for agreed changes.',
    '### From version only',block(history.minus),'### To version only',block(history.plus)].join('\n\n')+'\n';
  const evidence=el('details');
  evidence.append(el('summary','', 'Reply history · reference only'),el('p','meta','Messages may include rejected proposals.'),changesView(history));
  const details=el('div','changeTitle');
  for(const [prefix,row] of [['From',a],['To',b]]){
    const line=el('p');
    line.append(statusBadge(row),el('strong','',prefix+' · '+row.name));
    if(row.note)line.append(el('span','lineBreaks','\n'+row.note));
    details.append(line);
  }
  const unchanged=el('div','preserved');
  unchanged.append(el('strong','','Unchanged details and exclusions'));
  const list=el('ul');
  for(const line of kept)list.append(el('li','',line.replace(/^Detail · /,'')));
  unchanged.append(kept.length?list:el('div','','None retained.'));
  dialog('Compare versions',details,el('p','meta',summary),unchanged,changesView(diff),evidence,noteChoice,
    button('Download change log (.md)',()=>downloadText(buildLog(),'BriefReady-changes.md'),'primary'),
    button('Back to versions',versions,'link'));
}
function versions(){
  if(trial)return;
  let data;
  try{data=loadVersions()}catch{dialog('Versions',el('p','error','Storage unavailable. Use Preview to download your brief.'));return}
  const {rows,skipped}=data,box=el('div');
  if(skipped)box.append(el('p','error','Unreadable saved versions skipped · '+skipped));
  if(rows.length>=2){
    const fields=el('div','versionPick');
    function choose(label,index){
      const field=el('label','meta',label),select=el('select','versionField');
      rows.forEach(r=>select.add(new Option(r.name,r.name)));
      select.selectedIndex=index;field.append(select);fields.append(field);return select;
    }
    const from=choose('From',1),to=choose('To',0);
    const compare=button('Compare versions',()=>compareVersions(rows[from.selectedIndex],rows[to.selectedIndex]),'primary');
    from.onchange=to.onchange=()=>compare.disabled=from.selectedIndex===to.selectedIndex;
    box.append(fields,compare);
  }
  box.append(el('p','meta',rows.length?'Reopen an editable copy. Status changes leave the saved brief intact.':'Generate a brief and choose Save version. Save two to compare changes.'));
  // Prevent a stale tab from deleting or replacing a newer record with the same name.
  function modify(r,remove){
    try{
      const raw=localStorage.getItem(r.key);
      if(raw!==r.raw){versions();$('content').prepend(el('p','error','This version changed in another tab. Review the current list.'));return}
      if(remove)localStorage.removeItem(r.key);
      else writeChecked(r.key,{...JSON.parse(raw),approved:!r.approved});
      updateVersionCount();versions();
    }catch{dialog('Versions',el('p','error','Could not update this version. Check browser storage and retry.'),button('Back',versions))}
  }
  for(const r of rows){
    const item=el('div','saved'),count=r.draft.items.filter(i=>i.kind==='task'&&i.text.trim()).length;
    item.append(statusBadge(r),el('strong','',r.name),el('div','meta',new Date(r.time).toLocaleString()+' · '+count+' deliverable'+(count===1?'':'s')));
    if(r.note)item.append(el('p','memo',r.note));
    item.append(
      button('Reopen',()=>{
        const open=()=>{
          modal.close();clearHistory();selected=null;state=structuredClone(r.draft);dirty=true;
          input.value=state.source;back.hidden=true;$('entry').hidden=true;$('workspace').hidden=false;$('reset').hidden=false;
          source();render('review');remember();window.scrollTo(0,0);toast('Reopened · '+r.name);
        };
        if(state||input.value.trim())confirmChange('Replace current draft?','Unsaved changes will be lost. Saved versions stay intact.',open);
        else open();
      }),button(r.approved?'Mark as draft':'Mark approved',()=>modify(r,false),'link'),
      button('Delete',()=>confirmChange('Delete version?',r.name+' will be removed from this browser.',()=>modify(r,true)),'link danger'));
    box.append(item);
  }
  dialog('Saved versions',box);
}
$('saveApproval').onclick=saveVersion;$('versions').onclick=versions;
updateVersionCount();
// A timed trial has its own session. Only anonymous outcomes are kept after it ends.
const trialKey='briefready.r3.practice', logKey='briefready.r3.trialResults';
const scenarios={
  bakery:{title:'Bakery website',text:'Build a one-page bakery website. Add a cake enquiry form. No online payments. No login. Budget ₹15,000.'},
  reel:{title:'Hinglish reel',text:'Mujhe 45 sec ki reel chahiye, footage aap provide karna, captions nahi chahiye, music optional hai.'}
};
let trial=null,clock,backup;
function formatElapsed(seconds){
  return Math.floor(seconds/60)+':'+String(seconds%60).padStart(2,'0');
}
function elapsed(){return Math.max(0,Math.floor((Date.now()-trial.started)/1000))}
function trialBar(){
  clearInterval(clock);document.body.classList.toggle('testing',!!trial);
  $('trialBanner').hidden=!trial;
  if(!trial)return;
  const tick=()=>$('trialTime').textContent=formatElapsed(elapsed());
  tick();clock=setInterval(tick,1000);
  $('taskTitle').textContent=scenarios[trial.task].title;
}
function activeTrial(){
  try{
    const saved=JSON.parse(sessionStorage.getItem(trialKey));
    if(saved&&Object.hasOwn(scenarios,saved.info.task)&&Number.isFinite(saved.info.started)&&saved.data){
      trial=saved.info;trialBar();return saved.data;
    }
  }catch{}
  return null;
}
function startTrial(task){
  const error=$('trialError');
  if(trial||!Object.hasOwn(scenarios,task))return;
  if(!$('entry').hidden&&input.value.length>5000){error.textContent='Shorten the current request before starting a trial.';return}
  if(!remember()){error.textContent='Trial needs tab storage to protect your draft. Download your brief first and allow storage to retry.';return}
  const info={task,started:Date.now(),download:null};
  try{
    sessionStorage.setItem(trialKey,JSON.stringify({info,data:{entry:scenarios[task].text}}));
  }catch{error.textContent='Could not start the trial. Check available tab storage.';return}
  backup={draft:state,entry:$('entry').hidden?null:input.value,view,history:changes.slice(),dirty};
  trial=info;trialBar();modal.close();state=null;dirty=false;selected=null;clearHistory();
  $('quotation').replaceChildren();$('panel').replaceChildren();$('messages').replaceChildren();
  showEntry(scenarios[task].text);remember();
}
function recordDownload(text,filename){
  if(!trial||!state||!/^BriefReady-brief\.(?:md|txt)$/i.test(filename))return;
  // Capture only evidence about this export, never its contents or a score for the participant.
  if(text!==brief()&&text!==Updates.markdown(state))return;
  const exclusions=trial.task==='bakery'?[/payment/i,/log[ -]?in|sign[ -]?in/i]:[/caption|subtitle/i];
  const missing=exclusions.filter(re=>!state.items.some(i=>i.kind==='out'&&re.test(i.text))||
    state.items.some(i=>i.kind==='task'&&re.test(i.text))).length;
  trial.download={missing,seconds:elapsed(),format:filename.endsWith('.md')?'md':'txt'};
  remember();
}
function endTrial(){
  try{sessionStorage.removeItem(trialKey)}catch{}
  modal.close();trial=null;trialBar();state=null;selected=null;dirty=false;clearHistory();
  $('quotation').replaceChildren();$('panel').replaceChildren();$('messages').replaceChildren();
  showEntry('');
  if(backup){
    recover(backup);dirty=backup.dirty;changes.push(...backup.history);$('undo').disabled=!changes.length;backup=null;
  }else recover();
  remember();window.scrollTo(0,0);
}
function trialRows(){
  const raw=localStorage.getItem(logKey);
  if(!raw)return [];
  const rows=JSON.parse(raw);
  if(!Array.isArray(rows)||!rows.every(r=>r&&Object.hasOwn(scenarios,r.task)&&Number.isInteger(r.seconds)&&r.seconds>=0&&
    ['unaided','assisted','incomplete','unverified'].includes(r.result)&&['txt','md','none'].includes(r.format)&&
    (r.missing===null||Number.isInteger(r.missing)&&r.missing>=0&&r.missing<=2)))throw Error('Invalid results');
  return rows;
}
const outcomes={unaided:'Correct without help',assisted:'Correct with help',incomplete:'Incomplete or incorrect',unverified:'Unverified'};
function trialMarkdown(rows){
  const header=['# BriefReady usability trials','', 'Anonymous attempts on this device. One person may make more than one attempt.',
    'File outcomes come from the observer. The exclusion flag is an automated estimate for the last requested download.',
    '', '| Attempt | Task | Seconds | Download requested | Exclusions flagged | Observer outcome |',
    '| --- | --- | ---: | --- | ---: | --- |'];
  return header.concat(rows.map((r,i)=>'| '+[i+1,scenarios[r.task].title,r.seconds,r.format,r.missing??'N/A',outcomes[r.result]].join(' | ')+' |')).join('\n')+'\n';
}
function finishTrial(){
  if(!trial)return;
  const seconds=elapsed(),d=trial.download;
  const badge=el('p','preserved',scenarios[trial.task].title+' · '+formatElapsed(seconds)+' elapsed');
  const info=el('p','meta',d?'Last download requested at '+formatElapsed(d.seconds)+' · '+d.format.toUpperCase()+' · '+d.missing+' possible missed exclusions. Check the actual file before recording success.':'No brief download requested. You can resume or record an incomplete attempt.');
  const choice=dropdown([['unverified','No observer verification'],['incomplete','Incomplete or incorrect file'],
    ...(d?[['unaided','Correct file without help'],['assisted','Correct file with help']]:[])]);
  const err=el('p','error');err.setAttribute('role','alert');
  const actions=el('div','trialActions');
  const record=button('Save attempt',()=>{
    if(!trial||record.disabled)return;
    const row={task:trial.task,seconds,result:choice.value,missing:d?.missing??null,format:d?.format??'none'};
    try{
      const rows=trialRows();
      writeChecked(logKey,[...rows,row]);
    }catch{
      err.textContent='Could not save locally. Download this attempt before leaving.';
      if(!actions.querySelector('.fallback'))actions.append(button('Download attempt',()=>downloadText(trialMarkdown([row]),'BriefReady-attempt.md'),'link fallback'));
      return;
    }
    record.disabled=true;endTrial();dashboard();
  },'primary');
  actions.append(record,button('Resume',()=>modal.close(),'link'),button('Discard trial',()=>confirmChange('Discard this trial?','This attempt will be lost. Your original draft will return.',()=>{endTrial();toast('Trial discarded')}),'link danger'));
  dialog('Finish trial',badge,info,control('Observer assessment',choice),el('p','meta','Save only with permission. Attempts stay on this device. Saving or discarding restores the original draft.'),err,actions);
}
function dashboard(){
  if(trial){finishTrial();return}
  const box=el('div'),stats=el('div','trialStats'),actions=el('div','trialActions');
  let rows=[],broken=false;
  try{rows=trialRows()}catch{
    try{broken=!!localStorage.getItem(logKey)}catch{}
    box.append(el('p','error',broken?'The trial log is unreadable. Clear the log to record new attempts.':'Local storage is unavailable. You can still download an individual attempt.'));
  }
  const successes=rows.filter(r=>r.result==='unaided');
  const times=successes.map(r=>r.seconds).sort((a,b)=>a-b);
  const mid=Math.floor(times.length/2);
  const median=times.length?Math.round((times[mid]+times[Math.floor((times.length-1)/2)])/2):null;
  for(const [n,label] of [[rows.length,'Attempts'],[successes.length,'Correct unaided'],[median===null?'—':formatElapsed(median),'Median unaided']]){
    const cell=el('div');cell.append(el('strong','',String(n)),document.createTextNode(label));stats.append(cell);
  }
  const picker=dropdown(Object.entries(scenarios).map(([id,s])=>[id,s.title]));
  const err=el('p','error');err.id='trialError';err.setAttribute('role','alert');
  box.append(stats,el('h3','','Run a timed task'),el('p','meta','Prepare and download a brief from a sample request. The timer starts when the request appears. Your working draft is kept separately.'),
    control('Scenario',picker),el('p','meta','Get permission before timing another person. Each attempt counts separately. Only an observer who checked the exported file can confirm success.'),err);
  actions.append(button('Start timed trial',()=>startTrial(picker.value),'primary'));
  if(rows.length){
    actions.append(button('Download log (.md)',()=>downloadText(trialMarkdown(rows),'BriefReady-trials.md'),'link','download'));
  }
  if(rows.length||broken){
    actions.append(button('Clear log',()=>confirmChange('Clear trial log?','This permanently clears all attempts in this browser. Saved briefs are unaffected.',()=>{
        try{localStorage.removeItem(logKey);dashboard()}catch{toast('Could not clear the log.')}
      }),'link danger'));
  }
  box.append(actions);
  if(rows.length){
    const list=el('div','trialRows');
    rows.forEach((r,i)=>{
      const item=el('div');
      item.append(el('strong','','#'+(i+1)+' · '+scenarios[r.task].title+' · '+formatElapsed(r.seconds)),el('br'),
        el('span','meta',outcomes[r.result]+(r.missing===null?' · No download requested':' · Possible missed exclusions '+r.missing)));
      list.prepend(item);
    });
    box.append(list);
  }
  dialog('Usability trials',box);
}
$('trialBtn').onclick=dashboard;
$('finishTrial').onclick=finishTrial;

recover(activeTrial());remember();
for(const event of ['input','click','submit','change'])document.addEventListener(event,remember);
window.addEventListener('pagehide',remember);

</script>
</body></html>
'''

st.iframe(DOCUMENT, width="stretch", height=850,
          alt="BriefReady project brief builder")
