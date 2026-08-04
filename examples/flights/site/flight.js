const typeEl = document.querySelector("#flight-type");
const startEl = document.querySelector("#start-date");
const returnEl = document.querySelector("#return-date");
const bookBtn = document.querySelector("#book-btn");
const messageEl = document.querySelector("#message");
const errorEl = document.querySelector("#error");

function refreshConstraints() {
  const isReturn = typeEl.value === "return";
  returnEl.disabled = !isReturn;

  let ok = startEl.value !== "";
  if (isReturn) {
    ok = ok && returnEl.value !== "" && returnEl.value >= startEl.value;
  }
  bookBtn.disabled = !ok;
}

async function loadOptions() {
  errorEl.hidden = true;
  messageEl.hidden = true;

  const res = await fetch("/api/options");
  const data = await res.json();

  typeEl.innerHTML = "";
  for (const t of data.flightTypes) {
    const opt = document.createElement("option");
    opt.value = t.id;
    opt.textContent = t.label;
    typeEl.appendChild(opt);
  }
  typeEl.value = data.defaultType;
  startEl.value = data.defaultStart;
  returnEl.value = data.defaultReturn;

  typeEl.disabled = false;
  startEl.disabled = false;
  refreshConstraints();
}

async function book() {
  errorEl.hidden = true;
  messageEl.hidden = true;
  bookBtn.disabled = true;

  const res = await fetch("/api/book", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      type: typeEl.value,
      start: startEl.value,
      return: typeEl.value === "return" ? returnEl.value : "",
    }),
  });
  const data = await res.json();

  if (!res.ok) {
    errorEl.textContent = data.error;
    errorEl.hidden = false;
  } else {
    messageEl.textContent = data.message;
    messageEl.hidden = false;
  }
  refreshConstraints();
}

typeEl.addEventListener("change", refreshConstraints);
startEl.addEventListener("input", refreshConstraints);
returnEl.addEventListener("input", refreshConstraints);
bookBtn.addEventListener("click", book);

loadOptions();
