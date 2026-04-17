// Vigenere Cipher Frontend

async function startProcess() {
  const plaintext = document.getElementById("plaintext").value;
  const key = document.getElementById("key").value;

  if (!plaintext || !key) {
    alert("Enter plaintext and key");
    return;
  }

  document.getElementById("encryptBox").innerText = "---";
  document.getElementById("networkBox").innerText = "---";
  document.getElementById("decryptBox").innerText = "---";
  document.getElementById("finalText").innerText = "---";
  document.getElementById("processSteps").innerHTML = "";

  try {
    const response = await fetch('/api/vigenere', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ plaintext, key })
    });

    const data = await response.json();

    if (response.ok) {
      displayEncryption(data);
    } else {
      alert(data.error || 'Error processing');
    }
  } catch (error) {
    console.error('Error:', error);
    alert('An error occurred');
  }
}

function displayEncryption(data) {
  const processDiv = document.getElementById("processSteps");

  // Build encryption table
  let encHTML = `<h3>🔒 Encryption</h3><table>
    <tr><th>Plaintext</th>${data.plaintext_chars.map(c=>`<td>${c}</td>`).join("")}</tr>
    <tr><th>Key</th>${data.key_chars.map(c=>`<td>${c}</td>`).join("")}</tr>
    <tr><th>P (0–25)</th>${data.encryption_steps.map(s=>`<td>${s.p_val}</td>`).join("")}</tr>
    <tr><th>K (0–25)</th>${data.encryption_steps.map(s=>`<td>${s.k_val}</td>`).join("")}</tr>
    <tr><th>(P + K) mod 26</th>${data.encryption_steps.map(s=>`<td>(${s.p_val}+${s.k_val}) mod 26</td>`).join("")}</tr>
    <tr><th>C (0–25)</th>${data.encryption_steps.map(s=>`<td class="highlight">${s.c_val}</td>`).join("")}</tr>
  </table>`;

  processDiv.innerHTML = encHTML;
  document.getElementById("encryptBox").innerText = data.ciphertext;

  // Animate moving text
  let moving = document.getElementById("movingText");
  moving.innerText = data.ciphertext;
  moving.style.display = "block";
  moving.style.left = "80px";

  let pos = 80;
  let end = window.innerWidth - 300;

  let anim = setInterval(() => {
    pos += 5;
    moving.style.left = pos + "px";

    if (pos >= end) {
      clearInterval(anim);
      moving.style.display = "none";
      document.getElementById("networkBox").innerText =
        "Encrypted message travelling over network...";
      displayDecryption(data);
    }
  }, 20);
}

function displayDecryption(data) {
  const processDiv = document.getElementById("processSteps");

  // Build decryption table
  let decHTML = `<h3>🔓 Decryption</h3><table>
    <tr><th>Ciphertext</th>${data.ciphertext_chars.map(c=>`<td>${c}</td>`).join("")}</tr>
    <tr><th>Key</th>${data.key_chars.map(c=>`<td>${c}</td>`).join("")}</tr>
    <tr><th>C (0–25)</th>${data.decryption_steps.map(s=>`<td>${s.c_val}</td>`).join("")}</tr>
    <tr><th>K (0–25)</th>${data.decryption_steps.map(s=>`<td>${s.k_val}</td>`).join("")}</tr>
    <tr><th>(C − K + 26) mod 26</th>${data.decryption_steps.map(s=>`<td>(${s.c_val}-${s.k_val}+26) mod 26</td>`).join("")}</tr>
    <tr><th>P (0–25)</th>${data.decryption_steps.map(s=>`<td class="highlight">${s.p_val}</td>`).join("")}</tr>
  </table>`;

  document.getElementById("processSteps").innerHTML += decHTML;
  document.getElementById("decryptBox").innerText = data.final_text;
  document.getElementById("finalText").innerText = data.final_text;
}
