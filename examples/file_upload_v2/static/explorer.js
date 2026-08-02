const selectAll = document.getElementById("select-all");
const deleteBtn = document.getElementById("delete-btn");

function visibleChecks() {
  return [...document.querySelectorAll(".row-check")];
}

function syncSelectAll() {
  const boxes = visibleChecks();
  const n = boxes.filter((b) => b.checked).length;
  if (!selectAll) {
    return;
  }
  selectAll.indeterminate = n > 0 && n < boxes.length;
  selectAll.checked = boxes.length > 0 && n === boxes.length;
}

function syncDeleteButton() {
  if (!deleteBtn) {
    return;
  }
  const any = visibleChecks().some((b) => b.checked);
  deleteBtn.disabled = !any;
}

function syncUi() {
  syncSelectAll();
  syncDeleteButton();
}

if (selectAll) {
  // Use click + preventDefault so indeterminate → "select all" works reliably.
  selectAll.addEventListener("click", (e) => {
    e.preventDefault();
    const boxes = visibleChecks();
    const allOn = boxes.length > 0 && boxes.every((b) => b.checked);
    boxes.forEach((b) => {
      b.checked = !allOn;
    });
    syncUi();
  });
}

visibleChecks().forEach((box) => {
  box.addEventListener("change", syncUi);
});

syncUi();
