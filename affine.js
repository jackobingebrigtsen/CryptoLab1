const ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";

function charToNum(c) {
  return ALPHABET.indexOf(c);
}
function numToChar(n) {
  return ALPHABET[n];
}

function startAffine() {

  const text = plaintext.value.toUpperCase().replace(/[^A-Z]/g, "");
  const alpha = +a.value;
  const beta  = +b.value;

  if (!text || isNaN(alpha) || isNaN(beta)) {
    alert("Enter plaintext, α and β");
    return;
  }

  encryptBox.innerText = "---";
  networkBox.innerText = "---";
  decryptBox.innerText = "---";
  finalText.innerText = "---";

  const process = processSteps;
  process.innerHTML = "";

  /* ================= GIVEN ================= */
  process.innerHTML += `
    <h3>🔢 Given</h3>
    <p>α = <b>${alpha}</b>, β = <b>${beta}</b></p>
    <p>Plaintext: <b>${text}</b></p>
  `;

  /* ================= EXTENDED EUCLIDEAN ================= */
  const ee = extendedEuclidean(26, alpha);   // 👈 conceptually correct order

  process.innerHTML += `
    <h3>📐 Modular Inverse of α</h3>
    <p>gcd(26, ${alpha}) = <b>${ee.gcd}</b></p>
  `;

  if (ee.gcd !== 1) {
    process.innerHTML += `
      <p style="color:red">
        ❌ α has no modular inverse modulo 26
      </p>`;
    return;
  }

  /* ===== Euclidean Table (SAFE STRUCTURE) ===== */
  process.innerHTML += `
    <h4>Extended Euclidean Table</h4>
    <table>
      <thead>
        <tr>
          <th>i</th>
          <th>qᵢ</th>
          <th>rᵢ</th>
          <th>xᵢ</th>
          <th>yᵢ</th>
        </tr>
      </thead>
      <tbody id="affineEuclidBody"></tbody>
    </table>
  `;

  const tbody = document.getElementById("affineEuclidBody");

  ee.steps.forEach(s => {
    tbody.innerHTML += `
      <tr>
        <td>${s.i}</td>
        <td>${s.q}</td>
        <td>${s.r}</td>
        <td>${s.x}</td>
        <td>${s.y}</td>
      </tr>
    `;
  });

  /* ===== Manual Steps ===== */
  process.innerHTML += `<h4>Calculation Steps</h4><ul>`;
  ee.explanations.forEach(step => {
    process.innerHTML += `<li>${step}</li>`;
  });
  process.innerHTML += `</ul>`;

  /* ===== Modular Inverse ===== */
  const alphaInv = (ee.y % 26 + 26) % 26;  
  // because equation is: 26x + αy = 1

  process.innerHTML += `
    <p><b>α⁻¹ mod 26 = ${alphaInv}</b></p>
  `;

  /* ================= ENCRYPTION ================= */
  process.innerHTML += `<h3>🔒 Encryption</h3>`;

  let cipher = "";

  for (let ch of text) {
    let P = charToNum(ch);
    let C = (alpha * P + beta) % 26;
    cipher += numToChar(C);

    process.innerHTML += `
      <p>
        ${ch} → (${alpha}×${P} + ${beta}) mod 26
        = <b>${C}</b> → ${numToChar(C)}
      </p>
    `;
  }

  encryptBox.innerText = cipher;

  /* ================= ANIMATION ================= */
  movingText.innerText = cipher;
  movingText.style.display = "block";
  movingText.style.left = "80px";

  let pos = 80;
  let end = window.innerWidth - 300;

  let anim = setInterval(() => {
    pos += 5;
    movingText.style.left = pos + "px";
    if (pos >= end) {
      clearInterval(anim);
      movingText.style.display = "none";
      networkBox.innerText = "Encrypted message travelling over network...";
      decryptAffine(cipher, alphaInv, beta);
    }
  }, 20);
}

/* ================= DECRYPTION ================= */

function decryptAffine(cipher, alphaInv, beta) {

  let plain = "";
  processSteps.innerHTML += `<h3>🔓 Decryption</h3>`;

  for (let ch of cipher) {
    let C = charToNum(ch);
    let P = (alphaInv * (C - beta + 26)) % 26;
    plain += numToChar(P);

    processSteps.innerHTML += `
      <p>
        ${ch} → ${alphaInv}(${C} − ${beta}) mod 26
        = <b>${P}</b> → ${numToChar(P)}
      </p>
    `;
  }

  decryptBox.innerText = plain;
  finalText.innerText = plain;
}