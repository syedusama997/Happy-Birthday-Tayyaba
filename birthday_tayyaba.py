<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Happy Birthday Tayyaba ❤️</title>
<meta name="description" content="A birthday surprise for Tayyaba">
<style>
  :root { --pink:#ff4d8d; --gold:#ffd166; --mint:#7CFFB2; }
  * { margin:0; padding:0; box-sizing:border-box; }
  html, body { min-height:100%; }
  body {
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif; color:#fff; overflow-x:hidden;
    background: linear-gradient(135deg, #0f1b4d, #3a1c71, #b0306a, #ff7a59, #3a1c71, #0f1b4d);
    background-size: 400% 400%;
    background-attachment: fixed;
    animation: bgmove 20s ease-in-out infinite;
  }
  @keyframes bgmove { 0%{background-position:0% 50%} 50%{background-position:100% 50%} 100%{background-position:0% 50%} }
  body::before { content:""; position:fixed; inset:0; z-index:0; pointer-events:none;
    background: radial-gradient(ellipse at 50% 0%, rgba(255,255,255,.14), transparent 60%),
                radial-gradient(ellipse at 50% 120%, rgba(0,0,0,.35), transparent 60%); }
  canvas#fx { position:fixed; inset:0; width:100%; height:100%; z-index:0; pointer-events:none; }
  #stars { position:fixed; inset:0; z-index:0; }

  main { position:relative; z-index:2; min-height:100vh; display:flex; flex-direction:column; align-items:center;
    justify-content:center; gap:18px; padding:28px 16px 40px; text-align:center; }

  .cake { font-size:clamp(70px,16vw,120px); animation: bounce 2.2s ease-in-out infinite; filter: drop-shadow(0 0 28px rgba(255,209,102,.65)); }
  @keyframes bounce { 0%,100%{transform:translateY(0) scale(1)} 50%{transform:translateY(-14px) scale(1.07)} }

  h1 {
    font-size:clamp(34px,9vw,84px); font-weight:800; line-height:1.1;
    background:linear-gradient(90deg,#ff4d8d,#ffd166,#6ee7ff,#ff4d8d); background-size:300% 100%;
    -webkit-background-clip:text; background-clip:text; color:transparent;
    animation: shine 5s linear infinite, pop 1.2s cubic-bezier(.2,1.6,.4,1) both;
  }
  @keyframes shine { to { background-position:300% 0 } }
  @keyframes pop { from{transform:scale(0);opacity:0} to{transform:scale(1);opacity:1} }

  .name { font-size:clamp(34px,9vw,70px); font-weight:800; color:var(--gold); letter-spacing:2px;
    text-shadow:0 0 22px rgba(255,209,102,.8); animation: glow 2s ease-in-out infinite alternate; }
  @keyframes glow { from{text-shadow:0 0 10px rgba(255,209,102,.5)} to{text-shadow:0 0 42px rgba(255,209,102,1)} }

  /* terminal */
  .term { width:min(680px,100%); text-align:left; border-radius:14px; overflow:hidden;
    background:rgba(10,6,22,.78); border:1px solid rgba(255,255,255,.14); backdrop-filter:blur(8px);
    box-shadow:0 12px 50px rgba(255,77,141,.18); }
  .bar { display:flex; align-items:center; gap:7px; padding:10px 14px; background:rgba(255,255,255,.07); }
  .bar i { width:12px; height:12px; border-radius:50%; display:block; }
  .bar i:nth-child(1){background:#ff5f56} .bar i:nth-child(2){background:#ffbd2e} .bar i:nth-child(3){background:#27c93f}
  .bar span { margin-left:8px; font-size:13px; opacity:.6; font-family:ui-monospace,Menlo,Consolas,monospace; }
  #code { padding:16px 18px; min-height:210px; font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
    font-size:clamp(13px,3.2vw,17px); line-height:1.75; white-space:pre-wrap; color:#d6e9ff; }
  .kw { color:#ff79c6 } .fn { color:#50fa7b } .str { color:#f1fa8c } .cm { color:#7a7fa8; font-style:italic } .num { color:#bd93f9 }
  .cur { display:inline-block; width:8px; height:1.1em; background:var(--mint); vertical-align:-3px; animation: blink 1s steps(1) infinite; }
  @keyframes blink { 50% { opacity:0 } }

  #msg { min-height:3.4em; width:min(680px,100%); font-size:clamp(17px,3.8vw,25px); line-height:1.6; color:#ffe3f0;
    padding:14px 20px; border-radius:18px; background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.14); backdrop-filter:blur(6px); }

  button { padding:15px 36px; font-size:19px; font-weight:700; color:#fff; border:none; border-radius:999px; cursor:pointer;
    background:linear-gradient(135deg,#ff4d8d,#ff7a59); box-shadow:0 8px 30px rgba(255,77,141,.5);
    transition:transform .2s; animation: pulse 1.8s infinite; }
  button:hover { transform:scale(1.08); }
  @keyframes pulse { 0%{box-shadow:0 0 0 0 rgba(255,77,141,.6)} 70%{box-shadow:0 0 0 22px rgba(255,77,141,0)} 100%{box-shadow:0 0 0 0 rgba(255,77,141,0)} }

  .hint { font-size:13px; opacity:.55; }
  .footer { margin-top:6px; font-size:15px; color:var(--gold); opacity:.9; }

  /* ===== Love letter + sky lanterns ===== */
  #modal { position:fixed; inset:0; z-index:80; display:none; align-items:center; justify-content:center; overflow:hidden;
    background:rgba(6,1,16,.72); backdrop-filter:blur(4px); padding:18px; }
  #modal.show { display:flex; animation: fadein .5s; }
  @keyframes fadein { from{opacity:0} to{opacity:1} }

  .lantern { position:absolute; bottom:-90px; width:46px; height:58px; border-radius:14px 14px 18px 18px; pointer-events:none;
    background:radial-gradient(circle at 50% 70%, #fff3b0, #ffb347 55%, #ff7a3d);
    box-shadow:0 0 30px 10px rgba(255,170,60,.55); animation: lift linear forwards; }
  .lantern::before { content:""; position:absolute; top:-6px; left:6px; right:6px; height:8px; border-radius:6px; background:#a0522d; }
  .lantern::after  { content:""; position:absolute; bottom:-12px; left:50%; width:2px; height:12px; background:#a0522d; }
  @keyframes lift { to { transform:translateY(-125vh) translateX(var(--dx,30px)) rotate(8deg); opacity:.25; } }

  #envWrap { position:relative; z-index:2; text-align:center; }
  .env { position:relative; width:min(300px,78vw); height:200px; margin:0 auto; cursor:pointer; animation: floaty 3s ease-in-out infinite; }
  @keyframes floaty { 50% { transform:translateY(-10px) } }
  .env .back { position:absolute; inset:0; background:#d9587d; border-radius:10px; box-shadow:0 20px 55px rgba(0,0,0,.55); }
  .env .paper { position:absolute; left:12%; right:12%; top:8%; height:84%; background:#fff8ec; border-radius:6px; z-index:2;
    display:flex; align-items:center; justify-content:center; font-size:40px; transition:transform .9s .5s ease; }
  .env .front { position:absolute; inset:0; z-index:3; background:#ff8fb0; border-radius:10px;
    clip-path:polygon(0 0, 50% 58%, 100% 0, 100% 100%, 0 100%); }
  .env .flap { position:absolute; left:0; right:0; top:0; height:58%; z-index:4; background:#ff6f9a;
    clip-path:polygon(0 0, 100% 0, 50% 100%); transform-origin:top; transition:transform .8s ease; }
  .env .seal { position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); z-index:5; font-size:34px; transition:opacity .3s;
    animation: beat 1.1s ease-in-out infinite; }
  @keyframes beat { 0%,100%{ transform:translate(-50%,-50%) scale(1) } 50%{ transform:translate(-50%,-50%) scale(1.25) } }
  .env.open { animation:none; }
  .env.open .flap { transform:rotateX(180deg); z-index:1; }
  .env.open .paper { transform:translateY(-72%); }
  .env.open .seal { opacity:0; }
  .envhint { margin-top:22px; font-size:17px; color:var(--gold); animation: blink 1.6s ease-in-out infinite; }

  #letterCard { display:none; position:relative; z-index:3; width:min(560px,100%); max-height:86vh; overflow:auto; padding:28px 26px 22px;
    border-radius:16px; background:linear-gradient(160deg,#fff8ec,#ffe6ee); color:#4a1f33; text-align:left;
    box-shadow:0 20px 70px rgba(255,77,141,.5); font-family:Georgia,"Times New Roman",serif;
    font-size:clamp(17px,3.8vw,22px); line-height:1.8; animation: unfold .8s cubic-bezier(.2,1.4,.4,1); }
  @keyframes unfold { from{ transform:scale(.3) rotate(-6deg); opacity:0 } to{ transform:none; opacity:1 } }
  #letterText { white-space:pre-wrap; min-height:11em; }
  #closeLetter { margin-top:14px; font-size:16px; padding:11px 26px; }
</style>
</head>
<body>
<canvas id="fx"></canvas>

<main>
  <div class="cake">🎂</div>
  <h1>Happy Birthday!</h1>
  <div class="name">❤️ Tayyaba ❤️</div>

  <div class="term">
    <div class="bar"><i></i><i></i><i></i><span>love.py</span></div>
    <div id="code"></div>
  </div>

  <div id="msg"></div>
  <button id="btn">💌 Dil Ki Baat Suno</button>
  <div class="hint">Screen par kahin bhi tap/click karo ✨</div>
  <div class="footer">Hamesha tumhara, Usama ❤️</div>
</main>

<div id="modal">
  <div id="envWrap">
    <div class="env" id="env">
      <div class="back"></div>
      <div class="paper">💌</div>
      <div class="front"></div>
      <div class="flap"></div>
      <div class="seal">❤️</div>
    </div>
    <p class="envhint">Khat par tap karke kholo 💌</p>
  </div>
  <div id="letterCard">
    <div id="letterText"></div>
    <div style="text-align:center"><button id="closeLetter">Dil mein rakh liya ❤️</button></div>
  </div>
</div>

<script>
/* ====== Sender ka naam yahan badlo ====== */
const FROM = "Usama";
document.querySelector(".footer").textContent = "Hamesha tumhara, " + FROM + " ❤️";

/* ====== Terminal code (typewriter) ====== */
const codeLines = [
  '<span class="cm"># love.py</span>',
  '<span class="kw">class</span> <span class="fn">Tayyaba</span>:',
  '    smile = <span class="num">True</span>',
  '    place_in_my_heart = <span class="str">"forever"</span>',
  '',
  '<span class="kw">def</span> <span class="fn">birthday</span>(today):',
  '    <span class="kw">if</span> today == Tayyaba.birthday:',
  '        <span class="fn">print</span>(<span class="str">"Happy Birthday, Tayyaba! 🎉"</span>)',
  '',
  '<span class="kw">while</span> <span class="num">True</span>:',
  '    <span class="fn">i_love</span>(Tayyaba)  <span class="cm"># yeh loop kabhi khatam nahi hoga</span>'
];
const codeEl = document.getElementById("code");
(function typeCode(){
  const html = codeLines.join("\n");
  // type by plain-text length while keeping the HTML tags intact
  let i = 0, out = "", inTag = false;
  function step(){
    if(i >= html.length){ codeEl.innerHTML = out + '<span class="cur"></span>'; return; }
    const ch = html[i++];
    out += ch;
    if(ch === "<") inTag = true;
    if(ch === ">") inTag = false;
    if(inTag){ return step(); }
    codeEl.innerHTML = out + '<span class="cur"></span>';
    setTimeout(step, ch === "\n" ? 260 : 24);
  }
  setTimeout(step, 700);
})();

/* ====== Wishes (typewriter loop) ====== */
const wishes = [
  "Ya Allah, Tayyaba ko hamesha khush, healthy aur salamat rakhna. Ameen 🤲",
  "Ya Allah, uski har jaiz khwahish poori farma aur uske sab dukh asaan kar de. Ameen 🤲",
  "Ya Allah, uski umr mein barkat de aur usay duniya aur aakhirat ki har bhalai ata farma. Ameen 🤲",
  "Ya Allah, uski zindagi ko sukoon, izzat aur kamyabi se bhar de. Ameen 🤲",
  "Ya Allah, hamara saath hamesha khair aur mohabbat ke saath rakhna. Ameen 🤲❤️"
];
const msgEl = document.getElementById("msg");
let wi = 0, ci = 0, del = false;
(function typeMsg(){
  const t = wishes[wi];
  if(!del){
    msgEl.textContent = t.slice(0, ++ci);
    if(ci === t.length){ del = true; return setTimeout(typeMsg, 2600); }
    setTimeout(typeMsg, 42);
  } else {
    msgEl.textContent = t.slice(0, --ci);
    if(ci === 0){ del = false; wi = (wi+1) % wishes.length; return setTimeout(typeMsg, 400); }
    setTimeout(typeMsg, 16);
  }
})();

/* ====== Canvas: stars, hearts, fireworks, confetti ====== */
const cv = document.getElementById("fx"), ctx = cv.getContext("2d");
let W, H;
function resize(){ W = cv.width = innerWidth; H = cv.height = innerHeight; }
addEventListener("resize", resize); resize();
const rand = (a,b) => Math.random()*(b-a)+a;
const colors = ["#ff4d8d","#ffd166","#6ee7ff","#b794f6","#7CFFB2","#ff7a59","#ffffff"];

const stars = Array.from({length:110}, () => ({x:rand(0,1), y:rand(0,1), r:rand(.4,1.6), p:rand(0,7), s:rand(.01,.04)}));
const hearts = [];
function addHeart(x){
  hearts.push({ x: x ?? rand(0,W), y: H+30, s: rand(14,38), v: rand(.6,2), w: rand(0,7), a: rand(.4,.9),
    c: ["#ff4d8d","#ff7aa8","#ff2e63","#ffb3d1"][Math.floor(rand(0,4))] });
}
function drawHeart(h){
  ctx.save(); ctx.translate(h.x,h.y); ctx.globalAlpha=h.a; ctx.fillStyle=h.c; ctx.shadowColor=h.c; ctx.shadowBlur=15;
  const k=h.s/30; ctx.scale(k,k); ctx.beginPath(); ctx.moveTo(0,8);
  ctx.bezierCurveTo(-30,-15,-12,-32,0,-14); ctx.bezierCurveTo(12,-32,30,-15,0,8); ctx.fill(); ctx.restore();
}
const parts = [];
function firework(x,y){
  const c = colors[Math.floor(rand(0,colors.length))];
  for(let i=0;i<72;i++){ const a=Math.PI*2*i/72, sp=rand(1.5,6.2);
    parts.push({x,y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,l:1,d:rand(.012,.025),c,g:.05,r:rand(1.5,3),k:0}); }
}
function confetti(n=170){
  for(let i=0;i<n;i++) parts.push({x:rand(0,W),y:rand(-H*.3,-10),vx:rand(-1.5,1.5),vy:rand(2,6),l:1,d:.003,
    c:colors[Math.floor(rand(0,colors.length))],g:.02,w:rand(6,12),h:rand(8,16),rot:rand(0,6),vr:rand(-.2,.2),k:1});
}
let t = 0;
function loop(){
  t++; ctx.clearRect(0,0,W,H);
  for(const s of stars){ s.p+=s.s; ctx.globalAlpha=.3+Math.abs(Math.sin(s.p))*.7; ctx.fillStyle="#fff";
    ctx.beginPath(); ctx.arc(s.x*W,s.y*H,s.r,0,7); ctx.fill(); }
  ctx.globalAlpha=1;
  if(t%14===0) addHeart();
  for(let i=hearts.length-1;i>=0;i--){ const h=hearts[i]; h.y-=h.v; h.w+=.03; h.x+=Math.sin(h.w)*.7; drawHeart(h); if(h.y<-50) hearts.splice(i,1); }
  if(t%150===0) firework(rand(W*.15,W*.85), rand(H*.1,H*.45));
  for(let i=parts.length-1;i>=0;i--){
    const p=parts[i]; p.x+=p.vx; p.y+=p.vy; p.vy+=p.g; p.l-=p.d;
    ctx.globalAlpha=Math.max(p.l,0); ctx.fillStyle=p.c;
    if(!p.k){ ctx.shadowColor=p.c; ctx.shadowBlur=10; ctx.beginPath(); ctx.arc(p.x,p.y,p.r,0,7); ctx.fill(); ctx.shadowBlur=0; }
    else { p.rot+=p.vr; ctx.save(); ctx.translate(p.x,p.y); ctx.rotate(p.rot); ctx.fillRect(-p.w/2,-p.h/2,p.w,p.h); ctx.restore(); }
    if(p.l<=0||p.y>H+30) parts.splice(i,1);
  }
  ctx.globalAlpha=1; requestAnimationFrame(loop);
}
loop();

addEventListener("pointerdown", e => {
  if(e.target.id === "btn" || e.target.closest("#modal")) return;
  firework(e.clientX, e.clientY);
  for(let i=0;i<6;i++) addHeart(e.clientX + rand(-40,40));
});
/* ====== Dil Ki Baat: khat + sky lanterns ====== */
const modal = document.getElementById("modal"), env = document.getElementById("env");
const envWrap = document.getElementById("envWrap"), letterCard = document.getElementById("letterCard");
const letterText = document.getElementById("letterText");

const LETTER = `Meri pyari Tayyaba,

Sal-girah bohat bohat mubarak ho! 🎂

Jab se tum meri zindagi mein aayi ho, har cheez mein rang aa gaye hain. Tumhari muskurahat meri sab se pasandeeda cheez hai, aur tumhari khushi meri sab se badi dua.

Main Allah ka shukar ada karta hoon ke usne tumhein meri zindagi ka hissa banaya.

Hamesha khush rehna, hamesha meri rehna.

Tumhara,
${FROM} ❤️`;

function launchLanterns(n){
  for(let i=0;i<n;i++){
    const l = document.createElement("div"); l.className = "lantern";
    const s = rand(.7,1.3);
    l.style.left = rand(3,94) + "%";
    l.style.transform = `scale(${s})`;
    l.style.setProperty("--dx", rand(-60,60) + "px");
    l.style.animationDuration = rand(8,15) + "s";
    l.style.animationDelay = rand(0,3.5) + "s";
    modal.appendChild(l);
    setTimeout(() => l.remove(), 20000);
  }
}
let letterTimer = null;
function typeLetter(){
  clearTimeout(letterTimer); let i = 0; letterText.textContent = "";
  (function step(){
    i++; letterText.textContent = LETTER.slice(0, i);
    if(i < LETTER.length) letterTimer = setTimeout(step, /[.,!?]/.test(LETTER[i-1]) ? 160 : 30);
  })();
}

document.getElementById("btn").addEventListener("click", () => {
  modal.querySelectorAll(".lantern").forEach(l => l.remove());
  env.classList.remove("open"); envWrap.style.display = "block"; letterCard.style.display = "none";
  modal.classList.add("show");
});
env.addEventListener("click", () => {
  if(env.classList.contains("open")) return;
  env.classList.add("open");
  launchLanterns(22);
  setTimeout(() => confetti(120), 600);
  setTimeout(() => {
    envWrap.style.display = "none"; letterCard.style.display = "block"; typeLetter();
  }, 2000);
});
document.getElementById("closeLetter").addEventListener("click", () => {
  clearTimeout(letterTimer);
  modal.classList.remove("show");
  modal.querySelectorAll(".lantern").forEach(l => l.remove());
  for(let i=0;i<30;i++) setTimeout(() => addHeart(), i*50);
  firework(W/2, H*.35);
});
setTimeout(()=>{ confetti(180); firework(W/2, H*.3); }, 600);
</script>
</body>
</html>
