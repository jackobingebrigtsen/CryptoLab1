/************************************************
 * EXTENDED EUCLIDEAN ALGORITHM (CLASS-ACCURATE)
 * Computes gcd(a,b) and x,y such that:
 * ax + by = gcd(a,b)
 ************************************************/

function extendedEuclidean(a, b) {

  let steps = [];
  let explanations = [];

  let r_prev = a, r = b;
  let x_prev = 1, x = 0;
  let y_prev = 0, y = 1;

  let i = 1;

  while (r !== 0) {
    let q = Math.floor(r_prev / r);

    let r_next = r_prev - q * r;
    let x_next = x_prev - q * x;
    let y_next = y_prev - q * y;

    // store table row
    steps.push({
      i: i,
      q: q,
      r: r,
      x: x,
      y: y
    });

    // store manual calculation steps
    explanations.push(`${r_prev} = ${q} × ${r} + ${r_next}`);
    explanations.push(`x${i} = ${x_prev} − ${q} × ${x} = ${x_next}`);
    explanations.push(`y${i} = ${y_prev} − ${q} × ${y} = ${y_next}`);

    r_prev = r;
    r = r_next;
    x_prev = x;
    x = x_next;
    y_prev = y;
    y = y_next;

    i++;
  }

  return {
    gcd: r_prev,
    x: x_prev,
    y: y_prev,
    steps: steps,
    explanations: explanations
  };
}

/* -------- STANDALONE EUCLIDEAN PAGE -------- */

function runEuclidean() {

  let a = parseInt(document.getElementById("numA").value);
  let b = parseInt(document.getElementById("numB").value);
  let out = document.getElementById("euclidResult");

  out.innerHTML = "";

  if (isNaN(a) || isNaN(b)) {
    out.innerHTML = "<p>Please enter valid numbers.</p>";
    return;
  }

  let res = extendedEuclidean(a, b);

  /* ===== TABLE (SAFE DOM STRUCTURE) ===== */
  out.innerHTML = `
    <h3>Extended Euclidean Table</h3>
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
      <tbody id="euclidBody"></tbody>
    </table>
  `;

  let tbody = document.getElementById("euclidBody");

  res.steps.forEach(s => {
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

  /* ===== MANUAL CALCULATION STEPS ===== */
  out.innerHTML += `<h3>Calculation Steps</h3><ul>`;

  res.explanations.forEach(step => {
    out.innerHTML += `<li>${step}</li>`;
  });

  out.innerHTML += `</ul>`;

  /* ===== FINAL RESULT ===== */
  out.innerHTML += `
    <p><b>gcd(${a}, ${b}) = ${res.gcd}</b></p>
    <p><b>${a}(${res.x}) + ${b}(${res.y}) = ${res.gcd}</b></p>
  `;
}
