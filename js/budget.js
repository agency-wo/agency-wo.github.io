/* /meta-ads/'s budget band: the slider moves the budget, our fee stays apart, the
   total is the two added, and the WhatsApp message carries the budget. Figures and
   words come from the band's data- attributes; this file holds no copy and no price.
   Without it the band shows the default budget and a plain WhatsApp link. */
(function () {
  "use strict";
  var bd = document.querySelector("[data-budget]");
  if (!bd) return;
  var d = bd.dataset;
  var r = bd.querySelector("#bd-r");
  var budget = bd.querySelector(".bd-budget");
  var sum = bd.querySelector(".bd-sum");
  var wa = bd.querySelector(".bd-wa");
  var fee = +d.fee;

  function money(n) {
    return d.money.replace("{n}", String(n).replace(/\B(?=(\d{3})+$)/g, d.sep));
  }
  function update() {
    var n = +r.value;
    budget.textContent = money(n);
    sum.textContent = d.from + " " + money(n + fee);
    r.style.setProperty("--at", ((n - r.min) / (r.max - r.min) * 100) + "%");
    wa.href = wa.href.split("?")[0] + "?text=" + encodeURIComponent(d.hi + " " + money(n) + ".");
  }
  r.addEventListener("input", update);
  update();
})();
