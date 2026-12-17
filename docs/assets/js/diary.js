(() => {
  const dialog = document.querySelector("#diary-search");
  const open = document.querySelector("#open-search");
  const input = dialog.querySelector("#search-input");
  input.placeholder = "글 검색";
  open.hidden = false;
  open.addEventListener("click", () => {
    dialog.showModal();
    input.focus();
  });
  dialog.addEventListener("click", event => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener("close", () => {
    document.documentElement.classList.remove("search-active");
  });
})();
