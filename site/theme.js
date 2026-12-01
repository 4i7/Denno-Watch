(() => {
  "use strict";
  const modes = ["auto", "light", "dark"];
  const labels = { auto: "自動", light: "ライト", dark: "ダーク" };
  const button = document.querySelector("#theme-toggle");
  let stored;
  try { stored = localStorage.getItem("denno-watch-theme"); } catch (_) { /* storage unavailable */ }
  function apply(mode) {
    document.documentElement.dataset.theme = mode;
    if (button) {
      button.title = `表示テーマ: ${labels[mode]}`;
      button.setAttribute("aria-label", button.title);
    }
  }
  apply(modes.includes(stored) ? stored : "auto");
  if (button) button.addEventListener("click", () => {
    const next = modes[(modes.indexOf(document.documentElement.dataset.theme) + 1) % modes.length];
    apply(next);
    try { localStorage.setItem("denno-watch-theme", next); } catch (_) { /* storage unavailable */ }
  });
})();
