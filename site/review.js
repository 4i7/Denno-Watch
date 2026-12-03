
(() => {
  "use strict";
  const labels = {current:"AI再検証済み・現行知見", historical:"AI再検証済み・時点記録", navigation:"AI再検証済み・索引・運用基準", expired:"再検証期限超過", changed:"本文・依存資料変更", partial:"部分確認", needs_revision:"要修正", inaccessible:"根拠取得不能", unreviewed:"未検証"};
  const complete = new Set(["current","historical","navigation"]);
  function stateAt(state, expires) {
    if (complete.has(state) && (!expires || !Number.isFinite(Date.parse(expires)) || Date.now() >= Date.parse(expires))) return "expired";
    return state;
  }
  function label(state, expires) { return labels[stateAt(state, expires)] || "状態不明"; }
  function coverage(data) {
    const element = document.querySelector("#review-coverage");
    if (!element) return;
    if (!data || !Array.isArray(data.documents)) { element.textContent = "再検証状況を取得できません。"; return; }
    const counts = {};
    for (const row of data.documents) {
      const s = stateAt(row.state, row.expiresAt);
      counts[s] = (counts[s] || 0) + 1;
    }
    element.textContent = "全 " + data.total + " 文書 ／ " + Object.keys(labels).filter(k => counts[k]).map(k => labels[k] + " " + counts[k] + "件").join(" ／ ");
  }
  function refresh() {
    document.querySelectorAll("[data-okf-stale]").forEach(el => {
      const value = el.dataset.okfStale;
      const invalid = el.dataset.okfMalformed === "true" || !Number.isFinite(Date.parse(value));
      el.textContent = "OKF再確認期限: " + value + (invalid ? "（不正な日時・鮮度不明）" : Date.now() >= Date.parse(value) ? "（期限到来）" : "");
    });
    document.querySelectorAll(".review-panel [data-review-state]").forEach(el => {
      el.textContent = label(el.dataset.reviewState, el.dataset.reviewExpires);
    });
  }
  window.DennoReview = {label, coverage};
  refresh();
  window.addEventListener("pageshow", refresh);
})();
