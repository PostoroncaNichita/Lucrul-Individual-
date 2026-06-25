function parseVector(raw) {
  if (!raw.trim()) return [];
  return raw.trim().split(/\s+/).map(Number);
}

function parseMatrix(raw) {
  if (!raw.trim()) return [];
  return raw
    .split(";")
    .map((row) => row.trim())
    .filter((row) => row.length > 0)
    .map((row) => row.split(/\s+/).map(Number));
}

function show(data) {
  document.getElementById("output").textContent = JSON.stringify(data, null, 2);
}

async function post(url, payload) {
  const res = await fetch(url, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(payload)
  });
  const data = await res.json();
  show(data);
}

async function runVector() {
  const payload = {
    operation: document.getElementById("vOp").value,
    v1: parseVector(document.getElementById("v1").value),
    v2: parseVector(document.getElementById("v2").value),
    scalar: document.getElementById("vScalar").value
  };
  await post("/api/vector", payload);
}

async function runMatrix() {
  const payload = {
    operation: document.getElementById("mOp").value,
    m1: parseMatrix(document.getElementById("m1").value),
    m2: parseMatrix(document.getElementById("m2").value),
    vector: parseVector(document.getElementById("mVec").value),
    b: parseVector(document.getElementById("mB").value)
  };
  await post("/api/matrix", payload);
}

async function runEquation() {
  const payload = {
    operation: document.getElementById("eOp").value,
    a: document.getElementById("ea").value,
    b: document.getElementById("eb").value,
    c: document.getElementById("ec").value,
    matrix: parseMatrix(document.getElementById("eMatrix").value),
    bVec: parseVector(document.getElementById("eB").value),
    b: parseVector(document.getElementById("eB").value)
  };
  await post("/api/equation", payload);
}

async function runFunction() {
  const payload = {
    operation: document.getElementById("fOp").value,
    coeffs: {
      a: document.getElementById("fa").value,
      b: document.getElementById("fb").value,
      c: document.getElementById("fc").value
    },
    left: document.getElementById("fLeft").value,
    right: document.getElementById("fRight").value,
    step: document.getElementById("fStep").value
  };
  await post("/api/function", payload);
}