
const API_BASE = "http://127.0.0.1:5000";
document.getElementById('analyzeQuick').addEventListener('click', async ()=>{
  const text = document.getElementById('text').value.trim();
  const out = document.getElementById('quickResult');
  out.style.display='none';
  if(!text){ alert('Please paste some text'); return; }
  out.textContent = 'Analyzing...'; out.style.display='block';
  try{
    const r = await fetch(API_BASE + '/api/predict_public', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({text})});
    const j = await r.json();
    if(j.error) out.textContent = 'Error: ' + j.error;
    else out.innerHTML = `<strong>${j.label}</strong><br/>Probability: ${(j.prob*100).toFixed(1)}%`;
  }catch(e){ out.textContent = 'Server error'; }
});
