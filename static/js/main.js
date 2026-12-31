const t=document.getElementById('themeToggle');if(localStorage.theme==='dark'){document.body.classList.add('dark');t&&t.classList.add('dark')};
t&&t.addEventListener('click',()=>{const d=document.body.classList.toggle('dark');t.classList.toggle('dark',d);localStorage.theme=d?'dark':'light'});
const m=document.getElementById('menuBtn'),n=document.getElementById('navLinks');m&&m.addEventListener('click',()=>n.classList.toggle('open'));
const io=new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting&&e.target.classList.add('visible')));document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
const path=location.pathname;document.querySelectorAll('.nav-links a').forEach(a=>{if(a.getAttribute('href')===path)a.classList.add('active')});
document.addEventListener('mousemove',e=>{const x=(e.clientX/window.innerWidth-.5)*12;const y=(e.clientY/window.innerHeight-.5)*12;document.querySelectorAll('.dashboard').forEach(d=>d.style.transform=`translate(${x}px,${y}px)`)});