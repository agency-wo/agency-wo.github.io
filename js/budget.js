/* /meta-ads/'s budget card: the slider moves the budget, our fee stays apart, the
   two bars are scaled against the larger of the two, the total is both added, and
   the WhatsApp message carries the budget. Figures and words come from the card's
   data- attributes; this file holds no copy and no price. Without it the card
   shows the default budget and a plain WhatsApp link. */
(function () {
  "use strict";
  var bd = document.querySelector("[data-budget]");
  if (!bd) return;
  var d = bd.dataset;
  var r = bd.querySelector("#bd-r");
  var val = bd.querySelector(".bd-val");
  var budget = bd.querySelector(".bd-budget");
  var sum = bd.querySelector(".bd-sum");
  var wa = bd.querySelector(".bd-wa");
  var fee = +d.fee;

  function money(n) {
    return d.money.replace("{n}", String(n).replace(/\B(?=(\d{3})+$)/g, d.sep));
  }
  function update() {
    var n = +r.value;
    var top = Math.max(n, fee);
    val.textContent = money(n);
    budget.textContent = money(n);
    sum.textContent = d.from + " " + money(n + fee);
    r.style.setProperty("--at", ((n - r.min) / (r.max - r.min) * 100) + "%");
    bd.style.setProperty("--hb", (n / top * 100) + "%");
    bd.style.setProperty("--hf", (fee / top * 100) + "%");
    wa.href = wa.href.split("?")[0] + "?text=" + encodeURIComponent(d.hi + " " + money(n) + ".");
  }
  r.addEventListener("input", update);
  update();
})();
