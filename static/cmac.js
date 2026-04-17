function renderCMACResult(data) {
  const tagBox = document.getElementById('tagBox');
  const verifyBox = document.getElementById('verifyBox');
  const summaryBox = document.getElementById('summaryBox');
  const stepsEl = document.getElementById('processSteps');

  tagBox.innerText = data.tag || '---';

  if (typeof data.verified === 'boolean') {
    verifyBox.innerText = data.verified ? 'CMAC Verified' : 'CMAC Verification Failed';
  } else {
    verifyBox.innerText = '---';
  }

  summaryBox.innerText =
    `Message (hex): ${data.message_hex}\n` +
    `Key (hex): ${data.key_hex}\n` +
    `K1: ${data.k1}\n` +
    `K2: ${data.k2}`;

  const blockLines = data.blocks.map((block, index) => `Block ${index + 1}: ${block || '(empty)'}`);
  const intermediateLines = data.intermediate.length ? data.intermediate : ['No intermediate blocks'];

  stepsEl.innerText =
    `Complete last block: ${data.complete_block}\n` +
    blockLines.join('\n') +
    '\n\nIntermediate Values\n' +
    intermediateLines.join('\n') +
    (data.provided_tag ? `\n\nProvided Tag\n${data.provided_tag}` : '');
}

function showCMACError(message) {
  document.getElementById('tagBox').innerText = '---';
  document.getElementById('verifyBox').innerText = '---';
  document.getElementById('summaryBox').innerText = message;
  document.getElementById('processSteps').innerText = '';
}

function isHex(value) {
  return /^[0-9a-fA-F]+$/.test(value);
}

function validateCMACKey(key) {
  if (!key.trim()) {
    return 'Enter an AES key.';
  }

  if ([16, 24, 32].includes(key.length)) {
    return '';
  }

  if ([32, 48, 64].includes(key.length) && isHex(key)) {
    return '';
  }

  return 'Key must be 16/24/32 text characters or 32/48/64 hex characters.';
}

function postCMAC(url, payload) {
  return fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
  }).then(async (response) => {
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || 'Unable to process AES-CMAC');
    }
    return data;
  });
}

function computeCMAC() {
  const message = document.getElementById('message').value;
  const key = document.getElementById('key').value;
  const keyError = validateCMACKey(key);

  if (keyError) {
    showCMACError(keyError);
    return;
  }

  postCMAC('/api/cmac', { message, key })
    .then(renderCMACResult)
    .catch((error) => {
      showCMACError(error.message);
    });
}

function verifyCMAC() {
  const message = document.getElementById('message').value;
  const key = document.getElementById('key').value;
  const tag = document.getElementById('tag').value;
  const keyError = validateCMACKey(key);

  if (keyError) {
    showCMACError(keyError);
    return;
  }

  if (!tag.trim()) {
    showCMACError('Enter the tag you want to verify.');
    return;
  }

  if (!isHex(tag.trim()) || tag.trim().length !== 32) {
    showCMACError('Tag must be a 32-character hexadecimal value.');
    return;
  }

  postCMAC('/api/cmac/verify', { message, key, tag })
    .then(renderCMACResult)
    .catch((error) => {
      showCMACError(error.message);
    });
}
