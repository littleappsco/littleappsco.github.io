const sel='.row,.band,.feats,.tiers,.endcta,.tiles li',vh=()=>innerHeight||document.documentElement.clientHeight;
const show=el=>{el.classList.add('in');io&&io.unobserve(el)};
const io='IntersectionObserver' in window?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)show(e.target)}),{threshold:.12}):null;
const pending=[];
document.querySelectorAll(sel).forEach(el=>{if(!io||el.getBoundingClientRect().top<vh())return;el.classList.add('reveal');io.observe(el);pending.push(el)});
const sweep=()=>pending.forEach(el=>{const r=el.getBoundingClientRect();if(!el.classList.contains('in')&&r.top<vh()*.95&&r.bottom>0)show(el)});
addEventListener('scroll',()=>requestAnimationFrame(sweep),{passive:true});
setTimeout(sweep,1200);
