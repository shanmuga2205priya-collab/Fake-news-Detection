
const API_BASE = "http://127.0.0.1:5000";
async function postJSON(url,payload){ const r = await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)}); return r.json(); }

document.addEventListener('DOMContentLoaded', ()=>{
  const loginBtn = document.getElementById('loginBtn');
  const registerBtn = document.getElementById('registerBtn');
  const msg = document.getElementById('msg');
  const rmsg = document.getElementById('rmsg');

  if(loginBtn){
    loginBtn.addEventListener('click', async ()=>{
      const username = document.getElementById('username').value.trim();
      const password = document.getElementById('password').value;
      if(!username || !password){ msg.textContent = 'Please enter credentials'; return; }
      const res = await postJSON(API_BASE + '/api/login', {username, password});
      if(res.token){ localStorage.setItem('fnd_token', res.token); window.location = 'dashboard.html'; }
      else msg.textContent = res.error || 'Login failed';
    });
  }

  if(registerBtn){
    registerBtn.addEventListener('click', async ()=>{
      const username = document.getElementById('r-username').value.trim();
      const password = document.getElementById('r-password').value;
      const password2 = document.getElementById('r-password2').value;
      if(!username || !password){ rmsg.textContent = 'Please fill all fields'; return; }
      if(password !== password2){ rmsg.textContent = 'Passwords do not match'; return; }
      const res = await postJSON(API_BASE + '/api/register', {username, password});
      if(res.message){ alert('Registered! Please login.'); window.location='login.html'; }
      else rmsg.textContent = res.error || 'Registration failed';
    });
  }
});
