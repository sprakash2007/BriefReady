// Run with Node. Extract just the app's first three inline scripts, without the UI.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const source=fs.readFileSync('streamlit_app.py','utf8');
const scripts=Array.from(source.matchAll(/<script>([\s\S]*?)<\/script>/g),m=>m[1]);
const {review,Updates,runChecks}=vm.runInNewContext(scripts.slice(0,3).join('\n')+'\n;({review,Updates,runChecks})',{});
const failures=runChecks().filter(r=>!r.ok);
assert.equal(failures.length,0,JSON.stringify(failures));
const cases=[
 ['Edit a 5 minute video into a 30 second reel. I will provide all footage. Maybe include captions.',
   ['sourceLength:fact:5 minute','runtime:fact:30 second','footage:fact:Client','reel:task','captions:unclear']],
 ['Ek website chahiye bina login ke. Payment gateway nahi chahiye.', ['web:task','auth:out','pay:out']],
 ['Edit a reel. Final duration 30–45 seconds.', ['runtime:fact:30–45 seconds']],
 ['Edit a video. No music or voiceover.', ['video:task','music:out','voiceover:out']],
 ['Edit a video. Footage provided by us.', ['footage:fact:Client']],
 ['Mujhe 30 sec ki reel chahiye captions optional hai aur music mat lagana.', ['reel:task','runtime:fact:30','music:out','captions:unclear']],
 ['Background music nahi chahiye.', ['music:out']],
 ['Edit a reel. No captions or background music.', ['captions:out','music:out']],
 ['Mujhe 30 sec ki reel chahiye, footage main bhejunga, captions optional hai aur music mat lagana.',
   ['runtime:fact:30','footage:fact:Client','captions:unclear','music:out']],
 ['Video edit kar do. फुटेज हम देंगे। कैप्शन शायद चाहिए। Music नहीं चाहिए। Final cut 30 सेकंड.',
   ['runtime:fact:30','footage:fact:Client','captions:unclear','music:out']],
 ['Ek reel bana do. Footage aap provide karna. Captions nahi chahiye. Final duration 1 minute.',
   ['runtime:fact:1 minute','footage:fact:Editor','captions:out']],
 ['Ek website chahiye, login nahi chahiye aur gallery shayad baad mein. Budget ₹9,000.',
   ['web:task','auth:out','gallery:unclear','budget:fact:9,000']],
 ['Edit a 30-second video for Instagram with optional captions. We will supply the footage. No music.',
   ['runtime:fact:30','footage:fact:Client','captions:unclear','music:out']],
 ['Edit a reel. We cannot supply the footage. No subtitles.', ['footage:unclear','captions:out']],
 ['Please edit a video. Raw footage 40 minutes. Final cut 60 seconds. Add captions.',
   ['runtime:fact:60','captions:task']],
 ['Reel edit karo. Shayad captions add karo. No voiceover.', ['captions:unclear','voiceover:out']],
 ['Final runtime 30 seconds. Final runtime 50 seconds.', ['runtime:unclear']],
 ['Build a one-page bakery website. Add a cake enquiry form. No online payments. No login. Budget ₹15,000.',
   ['web:task','cake enquiry form:task','pay:out','auth:out','budget:fact:15,000']]
];
for(const [text,expected] of cases){
  const d=review(text);
  for(const i of d.items)assert.equal(text.slice(i.start,i.start+i.quote.length),i.quote);
  for(const spec of expected){
    const [key,kind,phrase='']=spec.split(':');
    assert(d.items.some(i=>i.key===key&&i.kind===kind&&i.text.includes(phrase)),text+' '+spec);
    if(kind!=='task')assert(!d.items.some(i=>i.key===key&&i.kind==='task'),text);
  }
}
assert.equal(review(cases[0][0]).items.filter(i=>i.kind==='task').length,1);
assert.equal(review('Background music nahi chahiye.').items.length,1);
const d=review(cases[8][0]), original=JSON.stringify(d);
const msg='Captions add kar do. Final cut 45 seconds ka rakho. Footage aap provide karna.';
const changes=Updates.propose(d,msg);
assert.equal(changes.filter(p=>p.conflicts&&!p.checked).length,2);
assert(changes.some(p=>p.checked&&p.row.key==='captions'));
for(const p of changes){assert(msg.includes(p.row.quote));p.checked=true}
const next=Updates.merge(d,msg,changes);
assert.equal(original,JSON.stringify(d));
assert.equal(Updates.propose(next,msg).length,0);
assert.equal(Updates.merge(next,msg,[]),next);
assert(next.items.some(i=>i.key==='runtime'&&i.text.includes('45')));
assert(next.items.some(i=>i.key==='footage'&&i.text.includes('Editor')));
assert(!next.items.some(i=>i.key==='runtime'&&i.text.includes('30')));
console.log(runChecks().length+' built-in checks, '+cases.length+' request cases and reply regression passed');
