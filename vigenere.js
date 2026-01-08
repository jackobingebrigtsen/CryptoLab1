const alphabet = [
  'A','B','C','D','E','F','G','H','I','J','K','L','M',
  'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
];

function charToNum(c) { return alphabet.indexOf(c); }
function numToChar(n) { return alphabet[n]; }

function generateKey(text, key) {
  let result = "";
  for (let i = 0; i < text.length; i++)
    result += key[i % key.length];
  return result;
}

function startProcess() {

  let plaintext = document.getElementById("plaintext").value
    .toUpperCase().replace(/[^A-Z]/g, "");
  let key = document.getElementById("key").value
    .toUpperCase().replace(/[^A-Z]/g, "");

  if (!plaintext || !key) {
    alert("Enter plaintext and key");
    return;
  }

  document.getElementById("encryptBox").innerText = "---";
  document.getElementById("networkBox").innerText = "---";
  document.getElementById("decryptBox").innerText = "---";
  document.getElementById("finalText").innerText = "---";

  let processDiv = document.getElementById("processSteps");
  processDiv.innerHTML = "";

  /* ================= ENCRYPTION ================= */

  let fullKey = generateKey(plaintext, key);
  let cipherText = "";

  let encHTML = `<h3>🔒 Encryption</h3><table>
    <tr><th>Plaintext</th>${[...plaintext].map(c=>`<td>${c}</td>`).join("")}</tr>
    <tr><th>Key</th>${[...fullKey].map(c=>`<td>${c}</td>`).join("")}</tr>
    <tr><th>P (0–25)</th>${[...plaintext].map(c=>`<td>${charToNum(c)}</td>`).join("")}</tr>
    <tr><th>K (0–25)</th>${[...fullKey].map(c=>`<td>${charToNum(c)}</td>`).join("")}</tr>
    <tr><th>(P + K) mod 26</th>`;

  let encRes = `<tr><th>C (0–25)</th>`;

  for (let i = 0; i < plaintext.length; i++) {
    let p = charToNum(plaintext[i]);
    let k = charToNum(fullKey[i]);
    let c = (p + k) % 26;
    encHTML += `<td>(${p}+${k}) mod 26</td>`;
    encRes += `<td class="highlight">${c}</td>`;
    cipherText += numToChar(c);
  }

  encHTML += `</tr>${encRes}</tr></table>`;
  processDiv.innerHTML += encHTML;

  document.getElementById("encryptBox").innerText = cipherText;

  /* ================= ANIMATION ================= */

  let moving = document.getElementById("movingText");
  moving.innerText = cipherText;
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
      decrypt(cipherText, key);
    }
  }, 20);
}

/* ================= DECRYPTION ================= */

function decrypt(cipherText, key) {

  let decKey = generateKey(cipherText, key);
  let finalText = "";

  let decHTML = `<h3>🔓 Decryption</h3><table>
    <tr><th>Ciphertext</th>${[...cipherText].map(c=>`<td>${c}</td>`).join("")}</tr>
    <tr><th>Key</th>${[...decKey].map(c=>`<td>${c}</td>`).join("")}</tr>
    <tr><th>C (0–25)</th>${[...cipherText].map(c=>`<td>${charToNum(c)}</td>`).join("")}</tr>
    <tr><th>K (0–25)</th>${[...decKey].map(c=>`<td>${charToNum(c)}</td>`).join("")}</tr>
    <tr><th>(C − K + 26) mod 26</th>`;

  let decRes = `<tr><th>P (0–25)</th>`;

  for (let i = 0; i < cipherText.length; i++) {
    let c = charToNum(cipherText[i]);
    let k = charToNum(decKey[i]);
    let p = (c - k + 26) % 26;
    decHTML += `<td>(${c}-${k}+26) mod 26</td>`;
    decRes += `<td class="highlight">${p}</td>`;
    finalText += numToChar(p);
  }

  decHTML += `</tr>${decRes}</tr></table>`;
  document.getElementById("processSteps").innerHTML += decHTML;

  document.getElementById("decryptBox").innerText = finalText;
  document.getElementById("finalText").innerText = finalText;
}