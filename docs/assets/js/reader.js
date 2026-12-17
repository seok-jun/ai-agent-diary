(() => {
  const story = document.querySelector(".story");
  const tools = document.querySelector(".reading-tools");
  const outline = tools.querySelector(".outline");
  const nav = outline.querySelector("nav");
  const bar = document.querySelector(".read-progress");
  const narrow = matchMedia("(max-width: 960px)");
  const headings = Array.from(story.querySelectorAll("h1[id], h2[id]"));
  const links = headings.map(heading => {
    const link = document.createElement("a");
    link.href = "#" + encodeURIComponent(heading.id);
    link.textContent = heading.textContent.trim();
    if (heading.tagName === "H1") link.className = "part";
    nav.append(link);
    return link;
  });

  // Keep the original in-body TOC available without JS and preserve its anchors.
  const original = story.querySelector("#markdown-toc");
  if (links.length) {
    if (original) {
      const block = original.closest("details") || original;
      block.hidden = true;
      // Keep subsection links from the authored outline, including code formatting.
      original.querySelectorAll(":scope > li > ol").forEach(list => {
        const hash = list.parentElement.querySelector("a").hash;
        const parent = links.find(link => link.hash === hash);
        if (parent) parent.after(list);
      });
    }
    tools.hidden = false;
  } else {
    tools.remove();
    story.parentElement.classList.add("no-outline");
  }

  function adaptOutline() {
    outline.open = !narrow.matches;
  }
  adaptOutline();
  narrow.addEventListener("change", adaptOutline);
  nav.addEventListener("click", event => {
    if (narrow.matches && event.target.closest("a")) outline.open = false;
  });
  outline.addEventListener("keydown", event => {
    if (event.key === "Escape" && narrow.matches) {
      outline.open = false;
      outline.querySelector("summary").focus();
    }
  });

  // Stack wide, regular data tables on phones. Preserve complex headers as tables.
  for (const table of story.querySelectorAll("table")) {
    const labels = Array.from(table.tHead?.rows[0]?.cells || [], cell => cell.textContent.trim());
    if (labels.length < 4 || table.tHead.rows.length !== 1 || table.querySelector("[rowspan], [colspan]")) continue;
    for (const cell of table.querySelectorAll("tbody td")) {
      cell.dataset.label = labels[cell.cellIndex];
      // Keep mixed text, inline code and links together in one grid cell.
      const value = document.createElement("div");
      value.append(...cell.childNodes);
      cell.append(value);
    }
    table.classList.add("stackable");
  }

  const copy = tools.querySelector(".copy-url");
  if (navigator.clipboard) {
    copy.hidden = false;
    const status = tools.querySelector('[role="status"]');
    let timeout;
    copy.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(location.origin + location.pathname);
        status.textContent = "링크 복사됨";
      } catch {
        status.textContent = "주소창에서 복사해 주세요";
      }
      clearTimeout(timeout);
      timeout = setTimeout(() => { status.textContent = ""; }, 2500);
    });
  }

  let current = -1;
  let pending = false;
  function update() {
    pending = false;
    const bottom = story.getBoundingClientRect().bottom + scrollY;
    const distance = Math.max(1, bottom - innerHeight);
    const progress = Math.min(1, Math.max(0, scrollY / distance));
    bar.style.transform = "scaleX(" + progress + ")";
    if (!headings.length) return;
    let active = 0;
    const threshold = narrow.matches ? 92 : 60;
    for (let i = 0; i < headings.length; i++) {
      if (headings[i].getBoundingClientRect().top > threshold) break;
      active = i;
    }
    if (current === active) return;
    links[current]?.removeAttribute("aria-current");
    current = active;
    const selected = links[current];
    selected.setAttribute("aria-current", "location");
    if (!narrow.matches) {
      const y = selected.offsetTop;
      if (y < nav.scrollTop || y + selected.offsetHeight > nav.scrollTop + nav.clientHeight) {
        nav.scrollTop = y - nav.clientHeight / 3;
      }
    }
  }
  function schedule() {
    if (!pending) requestAnimationFrame(update);
    pending = true;
  }
  addEventListener("scroll", schedule, { passive: true });
  addEventListener("resize", schedule);
  new ResizeObserver(schedule).observe(story);
  update();
})();
