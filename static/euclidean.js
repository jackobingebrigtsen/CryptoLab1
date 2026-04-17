// Euclidean Algorithm Frontend

async function runEuclidean() {
  const a = document.getElementById("numA").value;
  const b = document.getElementById("numB").value;
  const out = document.getElementById("euclidResult");

  out.innerHTML = "";

  if (!a || !b) {
    out.innerHTML = "<p>Please enter valid numbers.</p>";
    return;
  }

  try {
    const response = await fetch('/api/euclidean', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ a: parseInt(a), b: parseInt(b) })
    });

    const data = await response.json();

    if (response.ok) {
      displayEuclidean(data, out);
    } else {
      out.innerHTML = "<p>Error processing request</p>";
    }
  } catch (error) {
    console.error('Error:', error);
    out.innerHTML = "<p>An error occurred</p>";
  }
}

function displayEuclidean(data, out) {
  let html = `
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
      <tbody>
  `;

  for (let s of data.steps) {
    html += `
      <tr>
        <td>${s.i}</td>
        <td>${s.q}</td>
        <td>${s.r}</td>
        <td>${s.x}</td>
        <td>${s.y}</td>
      </tr>
    `;
  }

  html += `
      </tbody>
    </table>
  `;

  html += `<h3>Calculation Steps</h3><ul>`;
  for (let exp of data.explanations) {
    html += `<li>${exp}</li>`;
  }
  html += `</ul>`;

  html += `<p><b>gcd(a, b) = ${data.gcd}</b></p>`;
  html += `<p><b>x = ${data.x}, y = ${data.y}</b></p>`;

  document.getElementById("euclidResult").innerHTML = html;
}
