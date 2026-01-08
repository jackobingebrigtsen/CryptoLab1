const alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"; // I/J combined

function generateMatrix(key) {
  key = key.toUpperCase().replace(/J/g, "I").replace(/[^A-Z]/g, "");
  let seen = new Set();
  let matrix = [];

  for (let ch of key + alphabet) {
    if (!seen.has(ch)) {
      seen.add(ch);
      matrix.push(ch);
    }
  }
  return matrix;
}

function displayMatrix(matrix) {
  let html = "<h3>🔑 Key Matrix</h3><table>";
  for (let i = 0; i < 5; i++) {
    html += "<tr>";
    for (let j = 0; j < 5; j++) {
      let ch = matrix[i * 5 + j];
      if (ch === "I") ch = "I/J";   // DISPLAY ONLY
      html += `<td>${ch}</td>`;
    }
    html += "</tr>";
  }
  html += "</table>";
  return html;
}

function preprocessText(text) {
  text = text.toUpperCase().replace(/J/g, "I").replace(/[^A-Z]/g, "");
  let digraphs = [];

  for (let i = 0; i < text.length; i++) {
    let a = text[i];
    let b = text[i + 1] || "X";

    if (a === b) {
      digraphs.push(a + "X");
    } else {
      digraphs.push(a + b);
      i++;
    }
  }
  if (digraphs[digraphs.length - 1].length === 1)
    digraphs[digraphs.length - 1] += "X";

  return digraphs;
}

function findPos(matrix, ch) {
  let idx = matrix.indexOf(ch);
  return { row: Math.floor(idx / 5), col: idx % 5 };
}

function playfairEncryptPair(a, b, matrix) {
  let p1 = findPos(matrix, a);
  let p2 = findPos(matrix, b);

  if (p1.row === p2.row) {
    return (
      matrix[p1.row * 5 + (p1.col + 1) % 5] +
      matrix[p2.row * 5 + (p2.col + 1) % 5]
    );
  } else if (p1.col === p2.col) {
    return (
      matrix[((p1.row + 1) % 5) * 5 + p1.col] +
      matrix[((p2.row + 1) % 5) * 5 + p2.col]
    );
  } else {
    return (
      matrix[p1.row * 5 + p2.col] +
      matrix[p2.row * 5 + p1.col]
    );
  }
}

function playfairDecryptPair(a, b, matrix) {
  let p1 = findPos(matrix, a);
  let p2 = findPos(matrix, b);

  if (p1.row === p2.row) {
    return (
      matrix[p1.row * 5 + (p1.col + 4) % 5] +
      matrix[p2.row * 5 + (p2.col + 4) % 5]
    );
  } else if (p1.col === p2.col) {
    return (
      matrix[((p1.row + 4) % 5) * 5 + p1.col] +
      matrix[((p2.row + 4) % 5) * 5 + p2.col]
    );
  } else {
    return (
      matrix[p1.row * 5 + p2.col] +
      matrix[p2.row * 5 + p1.col]
    );
  }
}

function startPlayfair() {

  let text = document.getElementById("plaintext").value;
  let key = document.getElementById("key").value;

  let process = document.getElementById("processSteps");
  process.innerHTML = "";

  let matrix = generateMatrix(key);
  process.innerHTML += displayMatrix(matrix);

  let digraphs = preprocessText(text);
  process.innerHTML += `<p><b>Digraphs:</b> ${digraphs.join(" , ")}</p>`;

  let cipher = "";
  process.innerHTML += "<h3>🔒 Encryption</h3>";

  for (let d of digraphs) {
    let enc = playfairEncryptPair(d[0], d[1], matrix);
    process.innerHTML += `<p>${d} → ${enc}</p>`;
    cipher += enc;
  }

  document.getElementById("encryptBox").innerText = cipher;

  let moving = document.getElementById("movingText");
  moving.innerText = cipher;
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
      decryptPlayfair(cipher, matrix);
    }
  }, 20);
}

function decryptPlayfair(cipher, matrix) {
  let plain = "";
  let process = document.getElementById("processSteps");
  process.innerHTML += "<h3>🔓 Decryption</h3>";

  for (let i = 0; i < cipher.length; i += 2) {
    let dec = playfairDecryptPair(cipher[i], cipher[i + 1], matrix);
    process.innerHTML += `<p>${cipher[i]}${cipher[i + 1]} → ${dec}</p>`;
    plain += dec;
  }

  document.getElementById("decryptBox").innerText = plain;
  document.getElementById("finalText").innerText = plain;
}