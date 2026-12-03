/* The task builder on /sap/. What the visitor picks becomes the first WhatsApp
   message and the email, so a meeting request arrives already sorted. The words
   come from the page (legends, labels and the builder's data- attributes): this
   file holds no copy. Without it the builder's choices stay hidden and the page
   keeps a WhatsApp link with the plain meeting request. */
(function () {
  "use strict";
  var tb = document.querySelector("[data-tb]");
  if (!tb) return;
  var d = tb.dataset;
  var each = function (list, fn) { Array.prototype.forEach.call(list, fn); };
  var wa = tb.querySelector(".tb-wa");
  var mail = tb.querySelector(".tb-mail a");
  var msg = tb.querySelector(".tb-msg");

  function update() {
    var lines = [];
    each(tb.querySelectorAll(".tb-group"), function (g) {
      var picked = [];
      each(g.querySelectorAll(".tb-opt"), function (l) {
        var on = l.querySelector("input").checked;
        l.classList.toggle("is-on", on);
        if (on) picked.push(l.textContent.trim());
      });
      if (picked.length) lines.push(g.querySelector("legend").textContent.trim() + ": " + picked.join(", "));
    });
    var body = d.hi + (lines.length ? "\n" + lines.join("\n") : "");
    msg.textContent = lines.length ? lines.join("\n") : d.empty;
    wa.href = wa.href.split("?")[0] + "?text=" + encodeURIComponent(body);
    mail.href = mail.href.split("?")[0] + "?subject=" + encodeURIComponent(d.subject) +
      "&body=" + encodeURIComponent(body.replace(/\n/g, "\r\n"));
  }

  tb.classList.add("tb-live");
  tb.addEventListener("change", update);
  update();
})();
