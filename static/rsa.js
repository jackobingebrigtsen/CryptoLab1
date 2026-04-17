function runRSA() {
  const p = document.getElementById('p').value;
  const q = document.getElementById('q').value;
  const e = document.getElementById('e').value;
  const message = document.getElementById('message').value;

  const encryptBox = document.getElementById('encryptBox');
  const networkBox = document.getElementById('networkBox');
  const decryptBox = document.getElementById('decryptBox');
  const finalText = document.getElementById('finalText');
  const keyInfo = document.getElementById('keyInfo');
  const stepsEl = document.getElementById('processSteps');
  const moving = document.getElementById('movingText');

  if (!p || !q || !message) {
    alert('Enter p, q, and message');
    return;
  }

  encryptBox.innerText = '---';
  networkBox.innerText = '---';
  decryptBox.innerText = '---';
  finalText.innerText = '---';
  keyInfo.innerText = 'Working...';
  stepsEl.innerText = '';

  fetch('/api/rsa', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ p, q, e, message })
  })
    .then(async (response) => {
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.error || 'Unable to process RSA');
      }
      return data;
    })
    .then((data) => {
      encryptBox.innerText = `c = ${data.cipher}`;
      keyInfo.innerText =
        `Public key: (${data.e}, ${data.n})\n` +
        `Private key: (${data.d}, ${data.n})\n` +
        `phi(n): ${data.phi}`;

      stepsEl.innerText =
        'Key Generation\n' +
        data.key_generation_steps.join('\n') +
        '\n\nEncryption\n' +
        data.encryption_steps.join('\n') +
        '\n\nDecryption\n' +
        data.decryption_steps.join('\n');

      moving.style.display = 'block';
      moving.innerText = `c = ${data.cipher}`;
      moving.style.left = '80px';

      let pos = 80;
      const end = Math.max(260, window.innerWidth - 320);
      const animation = setInterval(() => {
        pos += 6;
        moving.style.left = `${pos}px`;

        if (pos >= end) {
          clearInterval(animation);
          moving.style.display = 'none';
          networkBox.innerText = `Ciphertext ${data.cipher} sent using public key (${data.e}, ${data.n})`;
          decryptBox.innerText = data.decrypted;
          finalText.innerText = data.decrypted;
        }
      }, 20);
    })
    .catch((error) => {
      keyInfo.innerText = error.message;
      stepsEl.innerText = '';
    });
}
