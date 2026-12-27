/* ضياء رزق – سَهلة | الاختبار المحاكي + بنك الأخطاء */
(function(){var s=document.createElement("style");s.textContent=
".mk-top{position:sticky;top:0;z-index:20;background:#14213d;color:#fff;padding:10px 14px;display:flex;align-items:center;gap:10px}"+
".mk-top h1{font:800 16px Cairo,sans-serif;margin:0;flex:1;color:#fff}"+
".mk-tm{font:900 17px Cairo,sans-serif;background:#fff;color:#14213d;border-radius:12px;padding:3px 12px;direction:ltr}.mk-tm.low{background:#e23a55;color:#fff}"+
".mk-ct{font:800 13px Cairo,sans-serif;color:#c9952b}"+
".mk-card{background:var(--card);border:1px solid var(--bd);border-radius:18px;padding:16px;margin:0 0 12px}"+
".mk-card h2{font:900 19px Cairo,sans-serif;margin:0 0 4px}.mk-card p{font:600 14px/1.9 Cairo,sans-serif;margin:0 0 10px;color:var(--mut)}"+
".mk-b{display:inline-block;border:0;border-radius:14px;padding:11px 18px;font:800 15px Cairo,sans-serif;background:#c9952b;color:#14213d!important;cursor:pointer;text-decoration:none;margin:4px 0 0 6px}"+
".mk-b.t{background:#0f766e;color:#fff!important}.mk-b.o{background:transparent;border:2px solid var(--bd);color:var(--ink)!important}.mk-b.r{background:#fde7eb;color:#b4233c!important}"+
".mk-q{background:var(--card);border-radius:18px;padding:16px;box-shadow:0 2px 10px #14213d12}"+
".mk-st{font:800 19px/1.9 'Noto Naskh Arabic',Cairo,serif;margin:0 0 12px}"+
".mk-op{display:block;width:100%;text-align:right;border:2px solid var(--bd);background:var(--op);border-radius:14px;padding:10px 14px;margin:8px 0;font:700 16px Cairo,sans-serif;color:var(--ink)!important;cursor:pointer}"+
".mk-op.sel{border-color:#0f766e;background:#0f766e14}"+
".mk-nav{display:flex;gap:8px;justify-content:space-between;margin:14px 0}"+
".mk-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(40px,1fr));gap:6px;margin:10px 0}"+
".mk-g{border:2px solid var(--bd);background:var(--card);border-radius:10px;height:38px;font:800 14px Cairo,sans-serif;color:var(--ink)!important;cursor:pointer}"+
".mk-g.a{background:#14213d;border-color:#14213d;color:#fff!important}.mk-g.f{border-color:#c9952b;box-shadow:inset 0 -4px 0 #c9952b}.mk-g.c{outline:3px solid #0f766e;outline-offset:1px}"+
".mk-card .mk-big{font:900 46px/1.3 Cairo,sans-serif;color:#0f766e;margin:0}"+
".mk-row{display:flex;align-items:center;gap:10px;margin:8px 0;font:700 14px Cairo,sans-serif}.mk-row span:first-child{width:120px}"+
".mk-bar{flex:1;height:12px;background:var(--bd);border-radius:6px;overflow:hidden}.mk-bar i{display:block;height:100%;background:#0f766e}.mk-bar i.w{background:#e23a55}"+
".mk-rv{border-inline-start:5px solid #18a058;background:var(--card);border-radius:14px;padding:12px 14px;margin:10px 0}.mk-rv.x{border-color:#e23a55}"+
".mk-rv.sk{border-color:#c9952b}.mk-rv small{display:block;font:800 12px Cairo,sans-serif;color:var(--mut)}.mk-rv .s{font:800 16px/1.8 'Noto Naskh Arabic',serif}.mk-rv .a{font:700 14px Cairo,sans-serif}"+
".mk-in{width:100%;border:2px solid var(--bd);border-radius:12px;padding:10px;font:700 15px Cairo,sans-serif;background:var(--card);color:var(--ink);margin:6px 0}"+
".dz-mk{display:grid;gap:14px}@media(min-width:760px){.dz-mk{grid-template-columns:1fr 1fr}}"+
".dz-mk .dz-card{border-top:5px solid #c9952b}.mk-hrow{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 14px}";
document.head.appendChild(s)})();
var TN={anal:"التناظر اللفظي",comp:"إكمال الجمل",ctx:"الخطأ السياقي",read:"استيعاب المقروء"},M=null,MT=null,MA=null,POOL=null;
function mStop(){if(MT){clearInterval(MT);MT=null}if(MA){clearTimeout(MA);MA=null}}
function ty(q){if(q.passage!=null)return"read";if(q.contextError)return"ctx";var s=q.stem;if(s.indexOf(":")>-1&&s.length<40)return"anal";if(s.indexOf("..")>-1||s.indexOf("…")>-1)return"comp";return"ctx"}
function shuf(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function bk(){try{return JSON.parse(localStorage.getItem("dz_mist")||"{}")}catch(e){return{}}}
function bkSave(b){try{localStorage.setItem("dz_mist",JSON.stringify(b))}catch(e){}}
function bkMark(n,no,ok){var b=bk(),k=n+"-"+no;if(ok)delete b[k];else b[k]=Date.now();bkSave(b)}
function bkN(){return Object.keys(bk()).length}
function qAt(n,no){var a=S[n];if(!a)return -1;for(var i=0;i<a.length;i++)if(a[i].no==no)return i;return -1}
var _pk=pick;pick=function(i,j){var was=picked[i],c=cur;_pk(i,j);if(was==null&&c!=null&&S[c]&&S[c][i])bkMark(c,S[c][i].no,j===S[c][i].answer)};
function pool(){if(POOL)return POOL;POOL={anal:[],comp:[],ctx:[],pas:{}};var seen={};NS.forEach(function(n){S[n].forEach(function(q,i){var key=nz(q.stem+"|"+q.options.join("|"));if(seen[key])return;seen[key]=1;var t=ty(q);if(t=="read")(POOL.pas[q.passage]=POOL.pas[q.passage]||[]).push({n:n,i:i});else POOL[t].push({n:n,i:i})})});return POOL}
function build(k){var p=pool(),out=[],c={anal:6*k,comp:4*k,ctx:4*k};["anal","comp","ctx"].forEach(function(t){out=out.concat(shuf(p[t].slice()).slice(0,c[t]))});
var need=10*k,ks=shuf(Object.keys(p.pas));for(var j=0;j<ks.length&&need>0;j++){var g=p.pas[ks[j]].slice(0,Math.min(4,need));out=out.concat(g);need-=g.length}return out}
function mStart(k,timed,list){mStop();var qs=list||build(k);if(!qs.length){mMenu();return}M={qs:qs,ans:{},flag:{},k:0,timed:timed,t0:Date.now(),end:Date.now()+qs.length*62500,bank:!!list};if(location.hash!=="#mock")history.pushState(null,"","#mock");if(timed)MT=setInterval(tick,1000);mRender()}
function fmt(ms){ms=Math.max(0,ms);var s=Math.round(ms/1000);return Math.floor(s/60)+":"+("0"+s%60).slice(-2)}
function tick(){var e=$("mt");if(!e||!M||M.done){clearInterval(MT);MT=null;return}var r=M.end-Date.now();e.textContent=fmt(r);if(r<180000)e.className="mk-tm low";if(r<=0)mFin()}
function hdr(t,extra){return '<div class="mk-top"><button type="button" class="sh-bk" aria-label="رجوع" onclick="mExit()">→</button><h1>'+t+'</h1>'+(extra||"")+'</div>'}
function mExit(){if(M&&!M.done&&Object.keys(M.ans).length&&!confirm("هل تريد الخروج من الاختبار؟ لن تُحفظ إجاباتك."))return;mStop();M=null;home()}
function mRender(){if(!M||M.done)return;cur=null;var it=M.qs[M.k],q=S[it.n][it.i],h=hdr(M.bank?"تدريب على أخطائي":"الاختبار المحاكي",(M.timed?'<span class="mk-tm" id="mt">'+fmt(M.end-Date.now())+'</span>':'')+'<span class="mk-ct">'+(M.k+1)+" من "+M.qs.length+"</span>");
h+='<div class="sh-wrap">';if(q.passage!=null&&P[q.passage])h+='<div class="sh-pas"><div class="sh-pt">'+esc(P[q.passage].title)+'</div><div class="sh-pbt">'+esc(P[q.passage].body)+'</div></div>';
h+='<div class="mk-q"><div class="mk-st">'+stem(q)+'</div>'+q.options.map(function(o,j){return '<button type="button" class="mk-op'+(M.ans[M.k]===j?" sel":"")+'" onclick="mPick('+j+')">'+AL[j]+") "+esc(o)+"</button>"}).join("")+"</div>";
h+='<div class="mk-nav"><button type="button" class="mk-b o" onclick="mGo('+(M.k-1)+')"'+(M.k?"":" disabled")+'>→ السابق</button><button type="button" class="mk-b o" onclick="mFlag()">'+(M.flag[M.k]?"★ معلَّم للمراجعة":"☆ علّم للمراجعة")+'</button>'+(M.k<M.qs.length-1?'<button type="button" class="mk-b t" onclick="mGo('+(M.k+1)+')">التالي ←</button>':'<button type="button" class="mk-b" onclick="mEnd()">إنهاء</button>')+"</div>";
h+='<div class="mk-card"><b>خريطة الأسئلة</b><div class="mk-grid">'+M.qs.map(function(x,i){return '<button type="button" class="mk-g'+(M.ans[i]!=null?" a":"")+(M.flag[i]?" f":"")+(i==M.k?" c":"")+'" onclick="mGo('+i+')">'+(i+1)+"</button>"}).join("")+'</div><button type="button" class="mk-b" onclick="mEnd()">إنهاء الاختبار وعرض النتيجة</button></div></div>';
$("app").innerHTML=h;scrollTo(0,0)}
function mPick(j){if(!M||M.done)return;M.ans[M.k]=j;if(MA){clearTimeout(MA);MA=null}if(M.k<M.qs.length-1){var k=M.k;MA=setTimeout(function(){MA=null;if(M&&!M.done&&M.k===k)mGo(k+1)},250)}else mRender()}
function mGo(i){if(!M||M.done)return;if(MA){clearTimeout(MA);MA=null}if(i<0||i>=M.qs.length)return;M.k=i;mRender()}
function mFlag(){if(!M||M.done)return;M.flag[M.k]=!M.flag[M.k];mRender()}
function mEnd(){if(!M||M.done)return;var u=M.qs.length-Object.keys(M.ans).length;if(u){var f=0;while(M.ans[f]!=null)f++;alert("باقي "+u+" سؤال ما جاوبت عليها. جاوب عليها أولًا قبل إنهاء الاختبار.");mGo(f);return}mFin()}
function mFin(){if(!M||M.done)return;M.done=true;mStop();M.used=Math.min(Date.now(),M.end)-M.t0;var by={};M.sc=0;M.sk=0;M.wr=[];M.skl=[];M.qs.forEach(function(it,i){var q=S[it.n][it.i],t=ty(q),a=M.ans[i],ok=a===q.answer;by[t]=by[t]||{c:0,n:0};by[t].n++;if(a==null){M.sk++;M.skl.push(it.n+"-"+q.no);return}if(ok){by[t].c++;M.sc++}else M.wr.push(it.n+"-"+q.no);bkMark(it.n,q.no,ok)});M.by=by;mResult()}
function mMsg(){var nm=(($("sn")||{}).value||snm||"").trim().replace(/[|\n\r]/g," "),t=M.qs.length,l="نتيجة الاختبار المحاكي – سَهلة\nالاسم: "+(nm||"—")+"\nالدرجة: "+M.sc+" من "+t+" ("+Math.round(M.sc*100/t)+"%)\nخاطئة: "+M.wr.length+" • متروكة: "+M.sk;Object.keys(M.by).forEach(function(k){l+="\n"+TN[k]+": "+M.by[k].c+" من "+M.by[k].n});if(M.timed)l+="\nالوقت: "+fmt(M.used);l+="\nأخطأ فيها (القسم-س): "+(M.wr.length?M.wr.join("، "):"لا يوجد");if(M.sk)l+="\nمتروكة (القسم-س): "+M.skl.join("، ");return l+"\n#SAHLAM|"+(nm||"—")+"|"+(M.bank?"bank":t)+"|"+M.sc+"|"+t+"|"+M.sk+"|"+M.wr.join(",")+"|"+Object.keys(M.by).map(function(k){return k+":"+M.by[k].c+"/"+M.by[k].n}).join(";")+"|"+(M.timed?Math.round(M.used/1000):"")}
function mNm(){var v=(($("sn")||{}).value||"").trim();if(!v){alert("اكتب اسمك أولًا");return false}snm=v;try{localStorage.setItem("sahla_name",v)}catch(e){}return true}
function mSend(){if(mNm())window.open("https://wa.me/"+WA+"?text="+encodeURIComponent(mMsg()),"_blank")}
function mCopy(b){if(mNm())cpTxt(b,mMsg())}
function mResult(){var t=M.qs.length,p=Math.round(M.sc*100/t),w=null,h=hdr("نتيجة "+(M.bank?"التدريب":"الاختبار"));
Object.keys(M.by).forEach(function(k){var r=M.by[k].c/M.by[k].n,rw=w==null?2:M.by[w].c/M.by[w].n;if(r<rw||(r==rw&&M.by[k].n>M.by[w].n))w=k});
h+='<div class="sh-wrap"><div class="mk-card" style="text-align:center"><p class="mk-big">'+p+'%</p><h2>'+M.sc+" من "+t+"</h2><p>صحيحة: "+M.sc+" • خاطئة: "+M.wr.length+" • متروكة: "+M.sk+"</p><p>"+(M.timed?"الوقت المستخدم: "+fmt(M.used)+" • ":"")+(p>=85?"ممتاز! حافظ على هذا المستوى.":p>=65?"جيد، وتقدر ترفعها بتركيز على نقطة ضعفك.":"تحتاج تدريبًا منظمًا، وابدأ بنقطة ضعفك.")+"</p></div>";
h+='<div class="mk-card"><h2>مستواك حسب نوع السؤال</h2>'+Object.keys(M.by).map(function(k){var r=Math.round(M.by[k].c*100/M.by[k].n);return '<div class="mk-row"><span>'+TN[k]+'</span><div class="mk-bar"><i class="'+(r<60?"w":"")+'" style="width:'+r+'%"></i></div><span>'+M.by[k].c+" من "+M.by[k].n+"</span></div>"}).join("")+(w&&M.by[w].c<M.by[w].n?'<p style="margin-top:8px">نقطة ضعفك الأوضح: <b>'+TN[w]+"</b>. أخطاؤك أُضيفت إلى بنك أخطائك لتعيد حلها.</p>":"")+(M.sk?'<p style="margin-top:8px">الأسئلة المتروكة ('+M.sk+') لا تُضاف إلى بنك أخطائك.</p>':"")+"</div>";
h+='<div class="mk-card"><h2>أرسل نتيجتك للأستاذ</h2><p>يرسل لك الأستاذ ضياء خطة تدريب مناسبة لنقاط ضعفك.</p><input id="sn" class="mk-in" placeholder="اكتب اسمك" value="'+esc(snm)+'" maxlength="40"><button type="button" class="mk-b t" onclick="mSend()">إرسال عبر واتساب</button><button type="button" class="mk-b o" onclick="mCopy(this)">نسخ النتيجة</button></div>';
h+='<div class="mk-hrow"><button type="button" class="mk-b" onclick="mStart(1,true)">اختبار محاكٍ جديد</button><button type="button" class="mk-b o" onclick="bkView()">بنك أخطائي ('+bkN()+')</button></div>';
h+='<div class="mk-card"><h2>مراجعة الإجابات</h2>'+M.qs.map(function(it,i){var q=S[it.n][it.i],a=M.ans[i],ok=a===q.answer;return '<div class="mk-rv'+(ok?"":a==null?" sk":" x")+'"><small>'+(i+1)+" • القسم "+it.n+" • س "+q.no+" • "+TN[ty(q)]+'</small><div class="s">'+stem(q)+'</div><div class="a">'+(a==null?"متروك (لم تُجب)":(ok?"✓ ":"✗ إجابتك: ")+AL[a]+") "+esc(q.options[a]))+(ok?"":'<br>الصحيحة: <b>'+AL[q.answer]+") "+esc(q.options[q.answer])+"</b>")+(q.note?"<br>"+esc(q.note):"")+(window.XB?XB(q):"")+'</div><a href="/qism/'+it.n+'/">صفحة القسم '+it.n+"</a></div>"}).join("")+"</div></div>";
$("app").innerHTML=h;scrollTo(0,0)}
function mMenu(){cur=null;mStop();M=null;if(location.hash!=="#mock")history.pushState(null,"","#mock");var h=hdr("الاختبار المحاكي")+'<div class="sh-wrap">';
h+='<div class="mk-card"><h2>⏱ محاكاة قسم لفظي</h2><p>24 سؤالًا في 25 دقيقة، مثل قسم الاختبار الحقيقي: تناظر لفظي، إكمال جمل، خطأ سياقي، واستيعاب مقروء. سؤال في كل شاشة، وتقدر ترجع وتعلّم الأسئلة للمراجعة، والإجابات تظهر في النهاية.</p><button type="button" class="mk-b" onclick="mStart(1,true)">ابدأ المحاكاة</button></div>';
h+='<div class="mk-card"><h2>🔥 اختبار مكثّف</h2><p>48 سؤالًا في 50 دقيقة، قسمان متتاليان لتدريب التركيز والسرعة.</p><button type="button" class="mk-b t" onclick="mStart(2,true)">ابدأ الاختبار المكثّف</button></div>';
h+='<div class="mk-card"><h2>📕 بنك أخطائي</h2><p>كل سؤال تخطئ فيه (في الأقسام أو المحاكاة) يُحفظ هنا تلقائيًا على جهازك، ويخرج منه عندما تحله صحيحًا.</p><button type="button" class="mk-b o" onclick="bkView()">افتح بنك أخطائي ('+bkN()+')</button></div></div>';
$("app").innerHTML=h;scrollTo(0,0)}
function bkList(){var b=bk(),out=[];Object.keys(b).sort(function(x,y){return b[y]-b[x]}).forEach(function(k){var a=k.split("-"),i=qAt(a[0],a[1]);if(i>-1)out.push({n:+a[0],i:i})});return out}
function bkView(){cur=null;mStop();M=null;if(location.hash!=="#bank")history.pushState(null,"","#bank");var L=bkList(),h=hdr("بنك أخطائي")+'<div class="sh-wrap">';
if(!L.length)h+='<div class="mk-card"><h2>البنك فارغ 👌</h2><p>حل الأقسام أو الاختبار المحاكي، وأي سؤال تخطئ فيه يظهر هنا تلقائيًا لتعيد حله.</p><button type="button" class="mk-b" onclick="mMenu()">ابدأ اختبارًا محاكيًا</button></div>';
else{h+='<div class="mk-card"><h2>'+L.length+" سؤال تحتاج مراجعة</h2><p>أعد حلها بدون وقت، وكل سؤال تحله صحيحًا يخرج من البنك.</p><button type=\"button\" class=\"mk-b\" onclick=\"bkPractice()\">تدرّب على أخطائي</button><button type=\"button\" class=\"mk-b r\" onclick=\"bkClear()\">مسح البنك</button></div>";
h+=L.map(function(it){var q=S[it.n][it.i];return '<div class="mk-rv x"><small>القسم '+it.n+" • س "+q.no+" • "+TN[ty(q)]+'</small><div class="s">'+stem(q)+'</div><a href="#" onclick="goQ('+it.n+","+it.i+');return false">افتحه في القسم</a></div>'}).join("")}
$("app").innerHTML=h+"</div>";scrollTo(0,0)}
function bkPractice(){var L=shuf(bkList()).slice(0,30);mStart(0,false,L)}
function bkClear(){if(confirm("مسح كل الأسئلة من بنك أخطائي؟")){bkSave({});bkView()}}
function mkLanding(){var s=$("search");if(!s||$("dzmk"))return;var d=document.createElement("section");d.className="dz-sec";d.id="dzmk";d.innerHTML='<h2>اختبر نفسك كأنك في يوم الاختبار</h2><p class="dz-sub">محاكاة بالوقت، وتقرير بنقاط ضعفك، وبنك يحفظ أخطاءك.</p><div class="dz-mk"><div class="dz-card"><div class="ic">⏱</div><h3>الاختبار المحاكي</h3><p>24 سؤالًا في 25 دقيقة بنفس توزيع القسم اللفظي، ونتيجة مفصلة حسب نوع السؤال.</p><button type="button" class="dz-btn sm" style="margin-top:10px" onclick="mMenu()">ابدأ المحاكاة</button></div><div class="dz-card"><div class="ic">📕</div><h3>بنك أخطائي</h3><p>كل سؤال تخطئ فيه يُحفظ تلقائيًا لتعيد حله حتى تتقنه. عندك الآن: '+bkN()+' سؤال.</p><button type="button" class="dz-btn sm" style="margin-top:10px" onclick="bkView()">افتح البنك</button></div></div>';s.after(d)}
function mkHome(){var w=document.querySelector(".sq-wrap");if(!w||$("mkh"))return;var d=document.createElement("div");d.className="mk-hrow";d.id="mkh";d.innerHTML='<button type="button" class="mk-b" onclick="mMenu()">⏱ اختبار محاكٍ</button><button type="button" class="mk-b o" onclick="bkView()">📕 بنك أخطائي ('+bkN()+')</button>';w.after(d)}
var _l3=landing;landing=function(){mStop();if(location.hash==="#mock"){mMenu();return}if(location.hash==="#bank"){bkView();return}_l3();mkLanding()};
var _h3=home;home=function(){mStop();M=null;_h3();mkHome()};
var _tp=tpanel;tpanel=function(){mStop();M=null;_tp();var n=document.querySelector(".sh-wrap .sh-note");if(n)n.textContent="ألصق هنا رسائل الطلاب (أو سجل المحادثة كله). تُجمَّع تلقائيًا نتائج الأقسام (السطور التي تبدأ بـ #SAHLA) ونتائج الاختبار المحاكي (#SAHLAM)."};
var _tc=tcalc;tcalc=function(){var raw=$("tin").value,hasS=/#SAHLA\|/.test(raw);_tc();var L=raw.match(/#SAHLAM\|[^\n\r]*/g)||[],seen={},R=[],W={},T={},sum=0,sk=0;
L.forEach(function(l){l=l.trim();var p=l.split("|");if(p.length<8||seen[l])return;var sc=+p[3],t=+p[4];if(!t||isNaN(sc))return;seen[l]=1;R.push({nm:p[1],k:p[2],sc:sc,t:t,sk:+p[5]||0,tm:+p[8]||0});sum+=sc*100/t;sk+=+p[5]||0;
(p[6]||"").split(",").filter(Boolean).forEach(function(x){W[x]=(W[x]||0)+1});(p[7]||"").split(";").forEach(function(x){var m=x.match(/^(\w+):(\d+)\/(\d+)$/);if(m&&TN[m[1]]){var o=T[m[1]]||(T[m[1]]={c:0,n:0});o.c+=+m[2];o.n+=+m[3]}})});
if(!R.length)return;var ws=Object.keys(W).sort(function(a,b){return W[b]-W[a]||(a<b?-1:1)});
var h='<div class="sh-pas"><div class="sh-pt">الاختبار المحاكي — '+R.length+' محاولة، متوسط '+Math.round(sum/R.length)+'%، متوسط المتروك '+(Math.round(sk*10/R.length)/10)+' سؤال</div><div class="sh-pb sh-pbt">'+R.map(function(r){return esc(r.nm)+": "+r.sc+" من "+r.t+" ("+Math.round(r.sc*100/r.t)+"%) • متروكة "+r.sk+(r.k=="bank"?" • تدريب على الأخطاء":"")+(r.tm?" • الوقت "+fmt(r.tm*1000):"")}).join("\n")+'\n\nحسب نوع السؤال (مجموع المحاولات): '+(Object.keys(T).length?Object.keys(T).map(function(k){return TN[k]+" "+T[k].c+" من "+T[k].n+" ("+Math.round(T[k].c*100/T[k].n)+"%)"}).join("  •  "):"—")+'\nالأسئلة الأكثر خطأً (عدد الطلاب): '+(ws.length?ws.slice(0,30).map(function(x){return x.replace(/^(\d+)-(\d+)$/,"القسم $1 س $2")+": "+W[x]}).join("  •  "):"لا أخطاء")+'</div></div>';
var o=$("tout");if(hasS)o.insertAdjacentHTML("beforeend",h);else o.innerHTML='<div class="sh-note">عدد نتائج المحاكي: '+R.length+'</div>'+h};
if(typeof S!=="undefined"&&S&&NS){if(location.hash==="#mock")mMenu();else if(location.hash==="#bank")bkView();else{mkLanding();mkHome()}}
