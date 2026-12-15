(function () {
  const KEY = "tracklist-kien-thuc-v1";
  function load() {
    try { return JSON.parse(localStorage.getItem(KEY) || "{}"); }
    catch (e) { return {}; }
  }
  function save(state) {
    localStorage.setItem(KEY, JSON.stringify(state));
  }
  function idsOf(raw) {
    return (raw || "").split(",").map(s => s.trim()).filter(Boolean);
  }
  function paintRoll() {
    const state = load();
    document.querySelectorAll("[data-roll]").forEach(el => {
      const ids = idsOf(el.dataset.roll);
      let n = 0;
      for (const id of ids) if (state[id]) n++;
      el.textContent = n + " / " + ids.length;
    });
  }
  function paintPage() {
    const boxes = [...document.querySelectorAll(".item input")];
    const doneEl = document.getElementById("stat-done");
    const leftEl = document.getElementById("stat-left");
    const meter = document.getElementById("meter");
    if (!boxes.length) return;
    const done = boxes.filter(b => b.checked).length;
    if (doneEl && !doneEl.dataset.roll) doneEl.textContent = String(done);
    if (leftEl) leftEl.textContent = String(boxes.length - done);
    if (meter) meter.style.width = (done / boxes.length * 100) + "%";
  }
  function applyFilter() {
    const q = document.getElementById("q");
    const only = document.getElementById("only-open");
    if (!q) return;
    const text = q.value.trim().toLowerCase();
    const openOnly = only && only.classList.contains("on");
    document.querySelectorAll(".item").forEach(item => {
      const box = item.querySelector("input");
      const hit = !text || item.dataset.text.includes(text);
      const open = !openOnly || !box.checked;
      item.style.display = hit && open ? "" : "none";
    });
    document.querySelectorAll("#root h3").forEach(h => {
      let n = h.nextElementSibling;
      let any = false;
      while (n && n.tagName !== "H3") {
        if (n.classList.contains("item") && n.style.display !== "none") any = true;
        n = n.nextElementSibling;
      }
      h.style.display = any ? "" : "none";
    });
    paintPage();
  }
  const dataNode = document.getElementById("data");
  if (dataNode) {
    const groups = JSON.parse(dataNode.textContent);
    const root = document.getElementById("root");
    let state = load();
    for (const group of groups) {
      const h = document.createElement("h3");
      h.textContent = group.title;
      root.appendChild(h);
      for (const row of group.items) {
        const id = row[0];
        const text = row[1];
        const tag = row[2] || "";
        const label = document.createElement("label");
        label.className = "item";
        label.dataset.text = (group.title + " " + text).toLowerCase();
        label.innerHTML = '<input type="checkbox"><span class="txt"></span><span class="tag"></span>';
        label.querySelector(".txt").textContent = text;
        label.querySelector(".tag").textContent = tag;
        const box = label.querySelector("input");
        box.dataset.id = id;
        box.checked = !!state[id];
        label.classList.toggle("done", box.checked);
        box.addEventListener("change", () => {
          state = load();
          if (box.checked) state[id] = true;
          else delete state[id];
          save(state);
          label.classList.toggle("done", box.checked);
          paintPage();
          paintRoll();
        });
        root.appendChild(label);
      }
    }
  }
  const q = document.getElementById("q");
  const only = document.getElementById("only-open");
  if (q) q.addEventListener("input", applyFilter);
  if (only) only.addEventListener("click", () => {
    only.classList.toggle("on");
    applyFilter();
  });
  const clear = document.getElementById("clear");
  if (clear) clear.addEventListener("click", () => {
    const scope = clear.dataset.scope || "page";
    if (scope === "all") {
      if (!confirm("Xóa mọi tick của toàn bộ tracklist trên trình duyệt này?")) return;
      save({});
      location.reload();
      return;
    }
    if (!confirm("Xóa tick của trang này?")) return;
    const state = load();
    document.querySelectorAll(".item input").forEach(box => {
      delete state[box.dataset.id];
      box.checked = false;
      box.closest(".item").classList.remove("done");
    });
    save(state);
    applyFilter();
    paintRoll();
  });
  applyFilter();
  paintPage();
  paintRoll();
})();
