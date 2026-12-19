const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.row,.band,.feats,.tiers,.endcta,.tiles li').forEach(el=>{el.classList.add('reveal');io.observe(el)});
