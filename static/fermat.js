function runFermat() {
  const a = document.getElementById('a').value;
  const p = document.getElementById('p').value;
  const resultBox = document.getElementById('resultBox');
  const stepsEl = document.getElementById('processSteps');

  fetch('/api/fermat', {
    method: 'POST', headers: {'Content-Type':'application/json'},
    body: JSON.stringify({a: a, p: p})
  }).then(r=>r.json()).then(j=>{
    if (j.error) { resultBox.innerText = j.error; stepsEl.innerText = ''; return; }

    resultBox.innerText = `a=${j.a}, p=${j.p} — Form1 ok: ${j.form1_ok}, Form2 ok: ${j.form2_ok}`;

    // render steps array
    if (Array.isArray(j.form1_steps)) {
      let out = '';
      for (const s of j.form1_steps) {
        out += `Step ${s.step}:\n  ${s.operation}\n  ${s.result}\n\n`;
      }
      stepsEl.innerText = out;
    } else {
      stepsEl.innerText = '';
    }
  });
}
