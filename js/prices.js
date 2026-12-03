/* The price board on /prices/. The figures come from the markup (data-cost), the
   words from the board's own data- attributes, so this file holds no copy and no
   price. Without it the board is a priced list. */
(function () {
  "use strict";
  var pb = document.querySelector("[data-pb]");
  if (!pb) return;
  var d = pb.dataset;
  var $ = function (s, el) { return (el || pb).querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(pb.querySelectorAll(s)); };
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function money(n) {
    var s = String(n).replace(/\B(?=(\d{3})+$)/g, d.sep);
    return d.money.replace("{n}", s);
  }
  function fill(t, n) { return t.replace("{n}", n); }

  var range = $(".pb-range input");
  var out = $(".pb-range output");
  var lines = $(".pb-lines");
  var totalN = $(".pb-total-n");
  var totalM = $(".pb-total-m");
  var wa = $(".pb-go a");
  var mail = $(".pb-mail a");
  var bar = $(".pb-bar b");
  var barM = $(".pb-bar span");
  var shown = 0, raf = 0;

  /* On a phone the steps stand side by side with only their price and name, and the
     picked one's words open here, under them. A copy, so it is hidden from screen
     readers: they already hear the words through each step's own label. */
  var stairs = $(".pb-stairs");
  var detail = document.createElement("div");
  detail.className = "pb-detail";
  detail.setAttribute("aria-hidden", "true");
  stairs.parentNode.insertBefore(detail, stairs.nextSibling);
  function unfold() {
    var steps = $$(".pb-step");
    var on = steps.filter(function (el) { return $("input", el).checked; })[0];
    detail.textContent = "";
    detail.hidden = !on;
    if (!on) return;
    detail.style.setProperty("--at", steps.indexOf(on));
    Array.prototype.forEach.call(on.querySelectorAll(".pb-text, .pb-li"), function (el) {
      var c = el.cloneNode(true);
      c.removeAttribute("id");
      detail.appendChild(c);
    });
  }

  function set(text) { totalN.textContent = text; if (bar) bar.textContent = text; }

  /* the total counts from the figure on screen to the new one */
  function run(to, label) {
    cancelAnimationFrame(raf);
    if (still || shown === to) { shown = to; set(label(to)); return; }
    var from = shown, t0 = 0;
    var tick = function (t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / 420);
      k = 1 - Math.pow(1 - k, 3);
      shown = Math.round(from + (to - from) * k);
      set(label(shown));
      if (k < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
  }

  function row(name, cost) {
    var li = document.createElement("li");
    var a = document.createElement("span"), b = document.createElement("span");
    a.textContent = name;
    b.textContent = cost;
    li.appendChild(a);
    li.appendChild(b);
    return li;
  }

  function update() {
    var once = 0, month = 0, from = false, text = [], rows = [];
    $$(".pb-step, .pb-add, .pb-none").forEach(function (el) {
      var inp = $("input", el);
      el.classList.toggle("is-on", inp.checked);
      if (el.parentNode.classList.contains("pb-row")) el.parentNode.classList.toggle("is-on", inp.checked);
      if (!inp.checked || !el.dataset.cost) return;
      var cost = +el.dataset.cost;
      var name = $(".pb-name", el).textContent;
      if (el.classList.contains("pb-step")) name = $("legend").textContent + ": " + name;
      var unit = $(".pb-unit", el) ? $(".pb-unit", el).textContent : "";
      var shownCost;
      if (el.dataset.per === "page") {
        cost *= +range.value;
        name += ", " + fill(d.pages, range.value);
        unit = "";
      }
      if (el.dataset.per === "month") month += cost; else once += cost;
      if (el.dataset.from && el.dataset.per !== "month") from = true;
      shownCost = (el.dataset.from ? d.from + " " : "") + money(cost) + (unit ? " " + unit : "");
      rows.push(row(name, shownCost));
      text.push("- " + name + ": " + shownCost);
    });
    unfold();

    lines.textContent = "";
    if (!rows.length) rows.push(row(d.empty, ""));
    rows.forEach(function (li) { lines.appendChild(li); });

    var label = function (n) { return from ? fill(d.total, money(n)) : money(n); };
    if (!once && month) {
      run(month, function (n) { return fill(d.monthOnly, money(n)); });
      totalM.textContent = "";
    } else {
      run(once, label);
      totalM.textContent = month ? fill(d.month, money(month)) : "";
    }
    if (barM) barM.textContent = totalM.textContent || d.see;

    if (range) {
      out.textContent = fill(d.pages, range.value);
      range.style.setProperty("--at", ((range.value - range.min) / (range.max - range.min) * 100) + "%");
    }
    var sum = (!once && month) ? fill(d.monthOnly, money(month)) : label(once) + (month ? " " + fill(d.month, money(month)) : "");
    var body = text.length ? d.hi + "\n" + text.join("\n") + "\n" + sum : d.hi;
    wa.href = wa.href.split("?")[0] + "?text=" + encodeURIComponent(body);
    mail.href = mail.href.split("?")[0] + "?subject=" + encodeURIComponent(d.subject) +
      "&body=" + encodeURIComponent(body.replace(/\n/g, "\r\n"));
  }

  pb.classList.add("pb-live");
  pb.addEventListener("change", update);
  if (range) range.addEventListener("input", update);
  update();
})();
