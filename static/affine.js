// Affine Cipher Frontend

async function startAffine() {
  const plaintext = document.getElementById("plaintext").value;
  const a = document.getElementById("a").value;
  const b = document.getElementById("b").value;

  if (!plaintext || !a || !b) {
    alert("Enter plaintext, α and β");
    return;
  }

  document.getElementById("encryptBox").innerText = "---";
  document.getElementById("networkBox").innerText = "---";
  document.getElementById("decryptBox").innerText = "---";
  document.getElementById("finalText").innerText = "---";
  document.getElementById("processSteps").innerHTML = "";

  try {
    const response = await fetch('/api/affine', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ plaintext, alpha: parseInt(a), beta: parseInt(b) })
    });

    const data = await response.json();

    if (response.ok) {
      displayAffine(data);
    } else {
      alert(data.error || 'Error processing');
    }
  } catch (error) {
    console.error('Error:', error);
    alert('An error occurred');
  }
}

function displayAffine(data) {
  const process = document.getElementById("processSteps");

  // Display given info
  process.innerHTML = `
    <h3>🔢 Given</h3>
    <p>α = <b>${data.alpha}</b>, β = <b>${data.beta}</b></p>
    <p>Plaintext: <b>${data.plaintext}</b></p>
  `;

  // Display Euclidean algorithm
  process.innerHTML += `
    <h3>📐 Modular Inverse of α</h3>
    <p>gcd(26, ${data.alpha}) = <b>${data.euclidean.gcd}</b></p>
  `;

  if (data.euclidean.gcd !== 1) {
    process.innerHTML += `
      <p style="color:red">
        ❌ α has no modular inverse modulo 26
      </p>`;
    return;
  }

  // Extended Euclidean Table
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
      <tbody>
  `;

  for (let s of data.euclidean.steps) {
    process.innerHTML += `
      <tr>
        <td>${s.i}</td>
        <td>${s.q}</td>
        <td>${s.r}</td>
        <td>${s.x}</td>
        <td>${s.y}</td>
      </tr>
    `;
  }

  process.innerHTML += `
      </tbody>
    </table>
  `;

  // Calculation steps
  process.innerHTML += `<h4>Calculation Steps</h4><ul>`;
  for (let step of data.euclidean.explanations) {
    process.innerHTML += `<li>${step}</li>`;
  }
  process.innerHTML += `</ul>`;

  process.innerHTML += `<p><b>α⁻¹ mod 26 = ${data.alpha_inv}</b></p>`;

  // Encryption
  process.innerHTML += `<h3>🔒 Encryption</h3>`;
  for (let step of data.encryption_steps) {
    process.innerHTML += `
      <p>
        ${step.plaintext} → (${step.alpha}×${step.p_val} + ${step.beta}) mod 26
        = <b>${step.c_val}</b> → ${step.ciphertext}
      </p>
    `;
  }

  document.getElementById("encryptBox").innerText = data.ciphertext;

  // Animation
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
      displayAffineDecryption(data);
    }
  }, 20);
}

function displayAffineDecryption(data) {
  const process = document.getElementById("processSteps");

  process.innerHTML += `<h3>🔓 Decryption</h3>`;

  for (let step of data.decryption_steps) {
    process.innerHTML += `
      <p>
        ${step.ciphertext} → ${step.alpha_inv}(${step.c_val} − ${step.beta}) mod 26
        = <b>${step.p_val}</b> → ${step.plaintext}
      </p>
    `;
  }

  document.getElementById("decryptBox").innerText = data.final_text;
  document.getElementById("finalText").innerText = data.final_text;
}
