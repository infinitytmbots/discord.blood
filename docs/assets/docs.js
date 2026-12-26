// The menus next to the reference: the package, the version, and what is on the page.
for (const id of ["docs-package", "docs-version"]) {
  const menu = document.getElementById(id);
  // Another version may have the same item at the same place.
  menu.addEventListener("change", () => { location.href = menu.value + (id === "docs-version" ? location.hash : ""); });
  // After going back, the browser would show the choice that led away.
  addEventListener("pageshow", () => { for (const one of menu.options) one.selected = one.defaultSelected; });
}

const list = document.getElementById("docs-items");
if (list) {
  // Groups of [link, ...links below it], under the title of a part if the page has parts.
  const headings = [...document.querySelectorAll("main :is(h2, h3, h4)[id]")];
  const parted = headings.some((one) => one.id.startsWith("part-"));
  const top = parted ? "H3" : "H2";
  let part, group;
  const rows = [];
  for (const heading of headings) {
    const name = heading.textContent.trim();
    if (heading.id.startsWith("part-")) {
      part = document.createElement("details");
      part.append(Object.assign(document.createElement("summary"), { textContent: name }));
      list.append(part);
      continue;
    }
    const link = Object.assign(document.createElement("a"), { href: "#" + heading.id, textContent: name });
    const isTop = heading.tagName === top || !group;
    if (isTop) {
      group = document.createElement("div");
      group.className = "docs-group";
      (part || list).append(group);
    } else {
      link.className = "docs-member";
      link.textContent = name.slice(name.indexOf("."));
    }
    group.append(link);
    rows.push({ name, short: link.textContent, link, group, part, heading });
  }

  // Not scrollIntoView, which would also stop the page on its way to an item.
  const menu = document.getElementById("site-nav");
  const show = (link) => {
    const [box, own] = [menu.getBoundingClientRect(), link.getBoundingClientRect()];
    if (own.top < box.top || own.bottom > box.bottom) menu.scrollTop += own.top - box.top - box.height / 3;
  };

  // Follows the reader: the group of the item at the top of the window is open.
  let current;
  const follow = () => {
    let now = rows[0];
    for (const row of rows) {
      if (row.heading.getBoundingClientRect().top > 120) break;
      now = row;
    }
    if (!now || now === current) return;
    current?.link.removeAttribute("aria-current");
    current?.group.classList.remove("open");
    if (current?.part && current.part !== now.part) current.part.open = false;
    now.link.setAttribute("aria-current", "location");
    now.group.classList.add("open");
    if (now.part) now.part.open = true;
    current = now;
    if (!filter.value) show(now.link);
  };

  const filter = document.getElementById("docs-filter");
  filter.addEventListener("input", () => {
    const wanted = filter.value.trim().toLowerCase();
    list.classList.toggle("filtered", wanted !== "");
    for (const row of rows) {
      // `mention` finds `User.mention`, but not everything in `AllowedMentions`.
      const searched = wanted.includes(".") ? row.name : row.short;
      row.link.hidden = wanted !== "" && !searched.toLowerCase().includes(wanted);
      row.link.textContent = wanted !== "" ? row.name : row.short;
    }
    for (const one of list.querySelectorAll("details")) {
      const any = [...one.querySelectorAll("a")].some((link) => !link.hidden);
      one.hidden = !any;
      one.open = wanted !== "" ? any : one === current?.part;
    }
  });

  let waiting = false;
  addEventListener("scroll", () => {
    if (waiting) return;
    waiting = true;
    requestAnimationFrame(() => { waiting = false; follow(); });
  }, { passive: true });
  follow();
}
