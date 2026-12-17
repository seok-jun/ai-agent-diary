(() => {
  const archive = document.querySelector("#articles");
  const filters = archive.querySelector(".filters");
  const order = archive.querySelector("select");
  const list = archive.querySelector(".entries");
  const entries = Array.from(list.children);
  const more = archive.querySelector("#show-more");
  const count = archive.querySelector("h2 span");
  const pageSize = 8;
  let group = "";
  let limit = pageSize;

  function render() {
    let total = 0;
    for (const item of list.children) {
      const match = !group || item.dataset.parent === group;
      item.hidden = !match || total >= limit;
      if (match) total++;
    }
    count.textContent = total;
    more.hidden = limit >= total;
  }

  filters.addEventListener("click", event => {
    const selected = event.target.closest("button");
    if (!selected) return;
    group = selected.dataset.group;
    for (const button of filters.children) {
      button.setAttribute("aria-pressed", button === selected);
    }
    limit = pageSize;
    render();
  });
  order.addEventListener("change", () => {
    list.replaceChildren(...(order.value === "new" ? entries : [...entries].reverse()));
    limit = pageSize;
    render();
  });
  more.addEventListener("click", () => {
    const next = list.querySelector("[hidden]" + (group ? '[data-parent="' + group + '"]' : ""));
    limit += pageSize;
    render();
    next?.querySelector("a").focus({ preventScroll: true });
  });
  filters.hidden = order.hidden = false;
  render();
})();
