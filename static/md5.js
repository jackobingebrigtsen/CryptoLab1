function runMD5() {
  const message = document.getElementById('message').value;
  const messageHexBox = document.getElementById('messageHexBox');
  const digestBox = document.getElementById('digestBox');
  const hashInfo = document.getElementById('hashInfo');
  const stepsEl = document.getElementById('processSteps');

  messageHexBox.innerText = '---';
  digestBox.innerText = '---';
  hashInfo.innerText = 'Working...';
  stepsEl.innerText = '';

  fetch('/api/md5', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message })
  })
    .then(async (response) => {
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.error || 'Unable to process MD5');
      }
      return data;
    })
    .then((data) => {
      messageHexBox.innerText = data.message_hex || '(empty)';
      digestBox.innerText = data.digest;

      hashInfo.innerText =
        `Message: ${data.message || '(empty)'}\n` +
        `Digest: ${data.digest}\n` +
        `Padded bytes: ${data.padded_hex.length / 2}`;

      stepsEl.innerText =
        'MD5 Steps\n' +
        data.steps.join('\n') +
        '\n\nChunk State Summary\n' +
        data.chunk_summaries.join('\n') +
        '\n\nPadded Message (hex)\n' +
        data.padded_hex;
    })
    .catch((error) => {
      hashInfo.innerText = error.message;
      stepsEl.innerText = '';
    });
}
