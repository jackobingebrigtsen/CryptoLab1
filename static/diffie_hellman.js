function runDiffieHellman() {
  const q = document.getElementById('q').value;
  const alpha = document.getElementById('alpha').value;
  const xa = document.getElementById('xa').value;
  const xb = document.getElementById('xb').value;

  const publicKeysBox = document.getElementById('publicKeysBox');
  const exchangeBox = document.getElementById('exchangeBox');
  const sharedSecretBox = document.getElementById('sharedSecretBox');
  const keyInfo = document.getElementById('keyInfo');
  const stepsEl = document.getElementById('processSteps');

  if (!q || !alpha || !xa || !xb) {
    keyInfo.innerText = 'Enter q, alpha, XA, and XB.';
    stepsEl.innerText = '';
    return;
  }

  publicKeysBox.innerText = '---';
  exchangeBox.innerText = '---';
  sharedSecretBox.innerText = '---';
  keyInfo.innerText = 'Working...';
  stepsEl.innerText = '';

  fetch('/api/diffie-hellman', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ q, alpha, xa, xb })
  })
    .then(async (response) => {
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.error || 'Unable to process Diffie-Hellman');
      }
      return data;
    })
    .then((data) => {
      publicKeysBox.innerText = `YA = ${data.ya}\nYB = ${data.yb}`;
      exchangeBox.innerText = `A sends ${data.ya}\nB sends ${data.yb}`;
      sharedSecretBox.innerText = `K = ${data.shared_secret}`;

      keyInfo.innerText =
        `Public values: q = ${data.q}, alpha = ${data.alpha}\n` +
        `phi(q): ${data.phi}\n` +
        `Prime factors of phi(q): ${data.factors.join(', ')}\n` +
        `Shared secret: ${data.shared_secret}`;

      stepsEl.innerText =
        'Validation\n' +
        data.validation_steps.join('\n') +
        '\n\nPrimitive Root Checks\n' +
        data.primitive_root_checks.join('\n') +
        '\n\nKey Generation\n' +
        data.key_generation_steps.join('\n') +
        '\n\nShared Secret\n' +
        data.shared_secret_steps.join('\n');
    })
    .catch((error) => {
      keyInfo.innerText = error.message;
      stepsEl.innerText = '';
    });
}
