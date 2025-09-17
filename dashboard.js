
const API_BASE = "http://127.0.0.1:5000";
document.addEventListener('DOMContentLoaded', ()=>{
  const token = localStorage.getItem('fnd_token');
  if(!token){ window.location='login.html'; return; }
  const analyze = document.getElementById('d-analyze');
  const txt = document.getElementById('d-text');
  const out = document.getElementById('d-result');
  const historyEl = document.getElementById('history');
  const logout = document.getElementById('logout');

  let history = JSON.parse(localStorage.getItem('fnd_history') || '[]');
  function renderHistory(){ historyEl.innerHTML = history.length? history.map(h=>`<div style="margin-bottom:8px"><strong>${h.label}</strong> — ${(h.prob*100).toFixed(1)}%<div style="font-size:12px;color:var(--muted)">${h.text.slice(0,120)}${h.text.length>120?'...':''}</div></div>`).join('') : 'No history yet.'; }
  renderHistory();

  analyze.addEventListener('click', async ()=>{
    const text = txt.value.trim(); if(!text){ alert('Paste text'); return; }
    out.style.display='block'; out.textContent='Analyzing...';
    try{
      const r = await fetch(API_BASE + '/api/predict', {method:'POST', headers:{'Content-Type':'application/json','Authorization':'Bearer '+token}, body:JSON.stringify({text})});
      const j = await r.json();
      if(j.error) out.textContent = 'Error: ' + j.error;
      else{
        out.innerHTML = `<strong>${j.label}</strong><br/>Probability: ${(j.prob*100).toFixed(1)}%`;
        history.unshift({label:j.label,prob:j.prob,text}); if(history.length>10) history.pop();
        localStorage.setItem('fnd_history', JSON.stringify(history)); renderHistory();
      }
    }catch(e){ out.textContent='Server error'; }
  });

  logout.addEventListener('click', ()=>{ localStorage.removeItem('fnd_token'); window.location='index.html'; });
});
