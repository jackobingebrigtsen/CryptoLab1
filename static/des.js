function setText(id, txt) { document.getElementById(id).innerText = txt; }

function startDES() {
  const pt = document.getElementById('pt').value;
  const key = document.getElementById('key').value;
  const blockMode = document.getElementById('blockMode').value;
  const encryptBox = document.getElementById('encryptBox');
  const networkBox = document.getElementById('networkBox');
  const decryptBox = document.getElementById('decryptBox');
  const finalText = document.getElementById('finalText');
  const stepsEl = document.getElementById('processSteps');
  const moving = document.getElementById('movingText');

  if (pt.length !== 8 || key.length !== 8) { alert('Plaintext and key must be 8 characters'); return; }

  fetch('/api/des', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ mode: 'encrypt', plaintext: pt, key: key, block_mode: blockMode }) })
    .then(r => r.json()).then(enc => {
      if (enc.error) { alert(enc.error); return; }
      encryptBox.innerText = enc.cipher_decimal.join(' ');
      stepsEl.innerText = enc.steps || '';

      moving.style.display = 'block'; moving.innerText = encryptBox.innerText;
      setTimeout(() => {
        networkBox.innerText = encryptBox.innerText; moving.style.display = 'none';

        fetch('/api/des', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ mode: 'decrypt', cipher: enc.cipher_decimal, key: key, block_mode: blockMode }) })
          .then(r => r.json()).then(dec => {
            if (dec.error) { alert(dec.error); return; }
            decryptBox.innerText = dec.plaintext; finalText.innerText = dec.plaintext;
            if (dec.steps) stepsEl.innerText += '\n\n--- Decrypt steps ---\n' + dec.steps;
          });

      }, 700);
    });
}
