// Playfair Cipher Frontend

async function startPlayfair() {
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
    const response = await fetch('/api/playfair', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ plaintext, key })
    });

    const data = await response.json();

    if (response.ok) {
      displayPlayfair(data);
    } else {
      alert(data.error || 'Error processing');
    }
  } catch (error) {
    console.error('Error:', error);
    alert('An error occurred');
  }
}

function displayPlayfair(data) {
  const process = document.getElementById("processSteps");

  // Display matrix
  let matrixHTML = `<h3>🔑 Key Matrix</h3><table>`;
  for (let i = 0; i < 5; i++) {
    matrixHTML += "<tr>";
    for (let j = 0; j < 5; j++) {
      matrixHTML += `<td>${data.matrix[i][j]}</td>`;
    }
    matrixHTML += "</tr>";
  }
  matrixHTML += "</table>";

  process.innerHTML = matrixHTML;
  process.innerHTML += `<p><b>Digraphs:</b> ${data.digraphs.join(" , ")}</p>`;

  // Display encryption
  process.innerHTML += "<h3>🔒 Encryption</h3>";
  for (let enc of data.encryption_steps) {
    process.innerHTML += `<p>${enc.plaintext} → ${enc.ciphertext}</p>`;
  }

  document.getElementById("encryptBox").innerText = data.ciphertext;

  // Animate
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
      displayPlayfairDecryption(data);
    }
  }, 20);
}

function displayPlayfairDecryption(data) {
  const process = document.getElementById("processSteps");
  process.innerHTML += "<h3>🔓 Decryption</h3>";

  for (let dec of data.decryption_steps) {
    process.innerHTML += `<p>${dec.ciphertext} → ${dec.plaintext}</p>`;
  }

  document.getElementById("decryptBox").innerText = data.final_text;
  document.getElementById("finalText").innerText = data.final_text;
}
