/* MINARANK. Zero dependencies.
   The finished page is the CSS default; this only adds choreography. If it
   never runs, the site still looks complete. */
(function () {
  "use strict";

  var docEl = document.documentElement;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  /* QA hook: ?static renders the finished page with no choreography, which is
     what no-JS and reduced-motion visitors get. */
  if (/[?&]static\b/.test(window.location.search)) reduce = true;

  if (!reduce) {
    docEl.classList.add("js");

    var played = false;
    var play = function () {
      if (played) return;
      played = true;
      requestAnimationFrame(function () {
        docEl.classList.add("play");
        setTimeout(function () {
          docEl.classList.add("played");
          docEl.classList.remove("play");
        }, 1900);
      });
    };
    var cap = setTimeout(play, 800);
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(function () { clearTimeout(cap); play(); });
    }

    /* Count-up on the stat strips. THE NUMBERS ARE NEVER RE-DERIVED: the
       final frame writes the exact source string back, so after the animation
       the DOM is byte-identical to the HTML the generator emitted, separators
       and suffixes included (71.1k, the Italian 71,1k, 1%). The animation is
       theatre; the value is the record's. */
    var countUp = function (el) {
      var end = el.textContent;
      var m = end.match(/^([^0-9]*)([0-9]+(?:[.,][0-9]+)?)(.*)$/);
      if (!m) return;
      var target = parseFloat(m[2].replace(",", "."));
      var decimals = (m[2].split(/[.,]/)[1] || "").length;
      var sep = m[2].indexOf(",") !== -1 ? "," : ".";
      var t0 = null;
      var DUR = 900;
      var step = function (ts) {
        if (t0 === null) t0 = ts;
        var p = Math.min((ts - t0) / DUR, 1);
        /* the hero's own ease-out: fast start, settled ending */
        var eased = 1 - Math.pow(1 - p, 3);
        if (p < 1) {
          var v = (target * eased).toFixed(decimals).replace(".", sep);
          el.textContent = m[1] + v + m[3];
          requestAnimationFrame(step);
        } else {
          el.textContent = end;   /* the source string, exactly */
        }
      };
      requestAnimationFrame(step);
    };

    if ("IntersectionObserver" in window) {
      var onSeen = function (entries, obs) {
        for (var i = 0; i < entries.length; i++) {
          if (entries[i].isIntersecting) {
            var el = entries[i].target;
            /* a group reveals its children on a small stagger. The delay is
               set through the CSSOM, which style-src does not govern; the cap
               keeps a 17-row list from taking a second to finish. The class
               lands 2 frames later so the delays are in place first; a single
               element needs no delay and reveals on the spot. */
            if (!el.hasAttribute("data-reveal-group")) {
              el.classList.add("in-view");
            } else {
              var kids = el.children;
              for (var k = 0; k < kids.length; k++) {
                kids[k].style.transitionDelay =
                  (Math.min(k, 6) * 70) + "ms";
              }
              /* two frames, so the delays land before the class flips */
              (function (g) {
                requestAnimationFrame(function () {
                  requestAnimationFrame(function () {
                    g.classList.add("in-view");
                  });
                });
              })(el);
              if (el.hasAttribute("data-count")) {
                el.querySelectorAll(".stat-n").forEach(countUp);
              }
            }
            obs.unobserve(el);
          }
        }
      };
      var io = new IntersectionObserver(onSeen, { threshold: 0.15, rootMargin: "0px 0px -10% 0px" });
      /* 2026-12-03: a group taller than the screen (the /work/ grid, about 3,000px)
         could not show 15% of itself on load, so it stayed invisible until scrolled.
         Those reveal as soon as any of them is on screen. */
      var ioTall = new IntersectionObserver(onSeen, { threshold: 0 });
      document.querySelectorAll("[data-reveal], [data-reveal-group]")
        .forEach(function (el) {
          (el.getBoundingClientRect().height > window.innerHeight * 0.8 ? ioTall : io).observe(el);
        });
    } else {
      document.querySelectorAll("[data-reveal], [data-reveal-group]")
        .forEach(function (el) { el.classList.add("in-view"); });
    }
  }

  /* ---- the footer clock -------------------------------------------------
     Local time in Durres, on the same logic as watch.al's clock.js: 3 hands
     rotated around one centre, with FRACTIONAL angles so the minute hand
     creeps between marks instead of jumping once a minute.

     Set once here, unconditionally, so a reduced-motion visitor still gets a
     clock telling the correct time -- it just does not tick. A frozen clock
     showing the right time is information; hiding it would leave a hole in
     the row and tell that reader less than everybody else gets.

     Ticking runs ONLY while the footer is on screen. A per-second DOM write
     on 96 pages, forever, to animate something below the fold nobody is
     looking at, is the sort of cost that never shows up in a screenshot. */
  var clock = document.querySelector(".foot-clock");
  if (clock) {
    var hands = {
      h: clock.querySelector(".fc-h"),
      m: clock.querySelector(".fc-m"),
      s: clock.querySelector(".fc-s"),
    };
    var setHands = function () {
      var now = new Date();
      var sec = now.getSeconds() + now.getMilliseconds() / 1000;
      var min = now.getMinutes() + sec / 60;
      var hr = (now.getHours() % 12) + min / 60;
      var put = function (el, deg) {
        if (el) el.setAttribute("transform", "rotate(" + deg + ",12,12)");
      };
      put(hands.h, hr * 30);
      put(hands.m, min * 6);
      put(hands.s, sec * 6);
    };
    setHands();

    if (!reduce) {
      var tick = null;
      var run = function (on) {
        if (on && !tick) { setHands(); tick = setInterval(setHands, 1000); }
        if (!on && tick) { clearInterval(tick); tick = null; }
      };
      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (es) {
          run(es[0].isIntersecting);
        }, { threshold: 0 }).observe(clock);
      } else {
        run(true);
      }
      /* a backgrounded tab throttles timers anyway; stopping is tidier and
         means the first frame back is correct rather than a second stale */
      document.addEventListener("visibilitychange", function () {
        run(!document.hidden &&
            clock.getBoundingClientRect().top < window.innerHeight);
      });
    }
  }

  /* mark the current section in the nav */
  var here = window.location.pathname.replace(/index\.html$/, "");
  document.querySelectorAll(".head-nav a[href^='/']").forEach(function (a) {
    var href = a.getAttribute("href");
    if (href.length > 1 && href.indexOf("#") === -1 && here.indexOf(href) === 0) {
      a.setAttribute("aria-current", "true");
    }
  });

  /* ---- header hairline, and the service spotlight -----------------------
     One scroll listener for both. A second listener would run a second rAF
     on every scroll event to do work that fits in the first one.

     THE SPOTLIGHT. Below 719px the 5 service doors collapse to one column and
     a phone has no hover, so the hover state main.css gives them never fires
     on the device this market reads on. This marks whichever door is nearest
     the middle of the viewport, which walks the reader through all 5 as the
     page moves. On a desktop :hover still wins, because a pointer deliberately
     on a door beats a guess made from scroll position.

     Skipped entirely when reduce is on: the doors are then exactly what CSS
     alone makes them, which is the contract at the top of this file. */
  var head = document.querySelector(".site-head");
  var doors = reduce ? [] :
    [].slice.call(document.querySelectorAll(".svc-list > li"));
  var near = null;

  var spotlight = function () {
    if (!doors.length) return;
    var mid = window.innerHeight / 2;
    /* one bounds check for the whole list before measuring 5 rects: scrolling
       anywhere else on the page costs 2 reads rather than 5.

       The test is whether the LIST intersects the viewport, so it is the
       first door's top against the bottom of the screen and the last door's
       bottom against the top of it. Reading last.top instead of first.top
       looks equivalent and is not: below 719px these 5 stack into a block
       taller than a phone, so the last door's top only comes on screen near
       the end of the list, and the spotlight sat dark for most of the scroll.
       The QA walk caught it -- it reached 1 door of 5. */
    var first = doors[0].getBoundingClientRect();
    var last = doors[doors.length - 1].getBoundingClientRect();
    var best = null;
    if (first.top < window.innerHeight && last.bottom > 0) {
      var bestGap = Infinity;
      for (var i = 0; i < doors.length; i++) {
        var r = doors[i].getBoundingClientRect();
        var gap = Math.abs((r.top + r.bottom) / 2 - mid);
        if (gap < bestGap) { bestGap = gap; best = doors[i]; }
      }
    }
    if (best === near) return;
    if (near) near.classList.remove("is-near");
    if (best) best.classList.add("is-near");
    near = best;
  };

  if (head || doors.length) {
    var ticking = false;
    var onScroll = function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () {
        if (head) head.classList.toggle("scrolled", window.scrollY > 24);
        spotlight();
        ticking = false;
      });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll, { passive: true });
    onScroll();
  }

  /* ---- the free audit form ------------------------------------------------
     Two submit paths, one result.

     No JS: a plain POST. Native validation runs, because novalidate is set
     from HERE and never from the markup: in the markup it would let a JS-off
     visitor send an empty form. Web3Forms returns to /start/?sent=1#sent and
     the :target rule in main.css reveals the confirmation before first paint.

     JS: intercept, post the same FormData, reveal the same panel in place.

     Rule 30 holds. Nothing here runs on load except the ?sent= check, and the
     request happens because somebody pressed a button.

     EVERY SENTENCE THIS SCRIPT SAYS COMES OFF THE FORM. There are three, and
     they used to be English literals down there, so an Italian visitor read
     Italian until the button was pressed and English afterwards. They are
     data- attributes emitted by shell.form_js, not an {en,it,sq} table in
     here: script-src has no unsafe-inline so a per-language script is out, and
     a table falls back to English on a language nobody told it about, which is
     the half-translated page the gate exists to catch. If any of the three is
     missing this whole block does not run and the native POST stands, which
     works and is already in the reader's language. */
  var audit = document.getElementById("audit");
  var af = document.getElementById("audit-form");

  /* the fragment should survive the redirect; this is the belt for when it
     does not, which is why the redirect carries both */
  if (audit && /[?&]sent=1(&|$)/.test(window.location.search)) {
    audit.classList.add("is-sent");
  }

  var doneEl = document.getElementById("sent");
  var say = document.getElementById("af-say");
  var send = document.getElementById("af-send");
  var sendText = document.getElementById("af-send-text");
  /* the words, in the page's own language */
  var T_SENDING = af && af.getAttribute("data-sending");
  var T_SENDING_SAY = af && af.getAttribute("data-sending-say");
  var T_ERROR = af && af.getAttribute("data-error");

  /* Which page earned the lead. 150 posts and no way to tell which one brought
     somebody, so the first page of the session rides along with the form and
     the notification names it.

     sessionStorage and not a cookie: it dies with the tab, never leaves this
     origin, and needs no banner. Wrapped in try/catch because private mode and
     "block site data" both throw on the first access rather than returning
     null, and a studio's contact form must not die for a metric. Failing that
     way leaves the field empty, which is an honest "we do not know". */
  try {
    var landedKey = "mr.landed";
    if (!sessionStorage.getItem(landedKey)) {
      sessionStorage.setItem(landedKey, location.pathname);
    }
    var landedField = document.querySelector('input[name="landed_on"]');
    if (landedField) {
      landedField.value = sessionStorage.getItem(landedKey) || location.pathname;
    }
  } catch (e) { /* no storage: the field stays empty and the form still sends */ }

  /* "I don't have a website yet". A required URL field turns away the one
     visitor this studio most wants: the business with no site at all, which is
     also what the Iglisi Watch case study is about. Ticking the box clears and
     disables the field, which drops it from validation and from the payload in
     one move.

     Deliberately OUTSIDE the upgrade below. That block declines on an old
     browser and leaves native validation in charge, and native validation is
     exactly what would still be demanding a URL. This has to hold in both
     cases. With JS off altogether the box cannot help, which is the one gap,
     and it is why `required` stays in the markup rather than being added here:
     a no-script visitor then gets a form that asks too much, rather than one
     that silently accepts an empty submission from everybody. */
  var noSite = document.getElementById("af-nosite");
  var urlField = document.getElementById("af-url");
  if (noSite && urlField) {
    var syncNoSite = function () {
      urlField.disabled = noSite.checked;
      urlField.required = !noSite.checked;
      if (noSite.checked) {
        urlField.value = "";
        urlField.setAttribute("aria-invalid", "false");
      }
    };
    noSite.addEventListener("change", syncNoSite);
    syncNoSite();          /* a reload can restore the box already ticked */
  }

  /* Every hook and every string, tested BEFORE novalidate is set. This used to
     read `af && audit && ...`, set novalidate, and then throw on the first
     missing hook: that leaves a form which still posts natively AND has had
     its native validation taken away, so an empty submit reaches Web3Forms.
     A missing hook now costs the upgrade and nothing else. */
  if (af && audit && doneEl && say && send && sendText &&
      T_SENDING && T_SENDING_SAY && T_ERROR &&
      window.fetch && window.FormData && af.checkValidity) {
    af.setAttribute("novalidate", "novalidate");

    var sendLabel = sendText.textContent;  /* read once, never hardcoded twice */
    var sending = false;

    var mark = function () {
      var req = af.querySelectorAll("input[required]");
      for (var i = 0; i < req.length; i++) {
        req[i].setAttribute("aria-invalid",
          req[i].checkValidity() ? "false" : "true");
      }
    };

    var settle = function (ok) {
      sending = false;
      send.disabled = false;
      sendText.textContent = sendLabel;
      if (ok) {
        say.classList.remove("is-err");
        say.textContent = "";
        audit.classList.add("is-sent");
        doneEl.focus();
      } else {
        /* never a dead button and never an alert(): name the other 2 ways */
        say.classList.add("is-err");
        say.textContent = T_ERROR;
        send.focus();
      }
    };

    af.addEventListener("submit", function (e) {
      e.preventDefault();
      if (sending) return;

      /* honeypot. Look sent, say nothing, never explain why. */
      var bot = af.querySelector("[name=botcheck]");
      if (bot && bot.checked) { audit.classList.add("is-sent"); return; }

      af.classList.add("was-validated");
      mark();
      if (!af.checkValidity()) {
        /* no summary message: the focused field announces its own label and
           its own error through aria-describedby, and 2 voices is noise */
        var bad = af.querySelector("input:invalid");
        if (bad) bad.focus();
        return;
      }

      sending = true;
      send.disabled = true;
      sendText.textContent = T_SENDING;
      /* disabling the button drops focus to the body, so this live region is
         the only thing telling a screen reader that anything happened */
      say.classList.remove("is-err");
      say.textContent = T_SENDING_SAY;

      window.fetch(af.getAttribute("action"), {
        method: "POST",
        body: new FormData(af)
      }).then(function (r) {
        return r.json();
      }).then(function (json) {
        settle(!!(json && json.success));
      }).catch(function () {
        settle(false);
      });
    });

    /* clear the red the moment somebody starts fixing it */
    af.addEventListener("input", function (e) {
      if (af.classList.contains("was-validated") && e.target.checkValidity()) {
        e.target.setAttribute("aria-invalid", "false");
      }
    });
  }

  /* ---- the blog filter ---------------------------------------------------
     Upgrades a page that already works. The service pills ship as anchors
     that jump to the group they name, so with scripting off the blog is a
     grouped list with a working table of contents rather than seven dead
     controls. Two things CANNOT work without JS and therefore ship hidden --
     the search box, and the "Your trade" pill, whose posts are spread across
     all five sections with no single anchor to point at. This function is
     what reveals them, so they appear only once they can do something.

     Filtering hides individual <li> and then hides any section left with
     nothing in it, because "Your trade" cuts across the five services. */
  var filterBar = document.querySelector("[data-blog-filter]");
  if (filterBar) {
    var searchBox = filterBar.querySelector("[data-blog-search]");
    var emptyMsg = filterBar.querySelector("[data-blog-empty]");
    var pillEls = [].slice.call(filterBar.querySelectorAll(".pill"));
    var listEl = document.querySelector("[data-blog-list]");
    var sections = [].slice.call(document.querySelectorAll("[data-group]"));
    var items = [].slice.call(document.querySelectorAll("[data-topic]"));
    var active = "all";

    /* The text the search reads is the text ON the page -- title plus summary
       -- rather than a copy in a data- attribute, which is how the two drift
       apart the first time somebody edits a post. */
    items.forEach(function (li) {
      li.__text = (li.textContent || "").toLowerCase();
    });

    /* Everything JS-only becomes visible now that JS is demonstrably running. */
    if (searchBox) searchBox.hidden = false;
    pillEls.forEach(function (a) { a.hidden = false; });

    var apply = function () {
      var q = searchBox ? searchBox.value.trim().toLowerCase() : "";
      var shown = 0;
      items.forEach(function (li) {
        var okTopic =
          active === "all" ||
          (active === "trade" ? li.hasAttribute("data-trade")
                              : li.getAttribute("data-topic") === active);
        var okText = !q || li.__text.indexOf(q) !== -1;
        var show = okTopic && okText;
        li.hidden = !show;
        if (show) shown++;
      });
      /* A heading over nothing reads as a bug, so a section with no visible
         row goes too. */
      sections.forEach(function (sec) {
        var any = [].slice.call(sec.querySelectorAll("[data-topic]"))
          .some(function (li) { return !li.hidden; });
        sec.hidden = !any;
      });
      if (emptyMsg) emptyMsg.hidden = shown !== 0;
      if (listEl) listEl.hidden = shown === 0;
    };

    pillEls.forEach(function (a) {
      a.addEventListener("click", function (e) {
        /* Only take over the click once the filter can actually answer it.
           Without this the anchor would still be the right behaviour. */
        e.preventDefault();
        active = a.getAttribute("data-filter") || "all";
        pillEls.forEach(function (o) {
          var on = o === a;
          o.classList.toggle("is-on", on);
          o.setAttribute("aria-pressed", on ? "true" : "false");
        });
        apply();
      });
    });

    if (searchBox) {
      searchBox.addEventListener("input", apply);
      /* type=search renders a clear button; it fires input, so nothing else
         is needed for it. Escape is the keyboard equivalent. */
      searchBox.addEventListener("keydown", function (e) {
        if (e.key === "Escape") { searchBox.value = ""; apply(); }
      });
    }
  }

  /* "Ask them yourself" (/audit/, the trade posts, the Iglisi case): the links follow what the
     visitor types. Nothing is fetched; each link is navigation the visitor
     chooses. An empty box falls back to its default, so a link never asks
     a question with a hole in it. */
  var ask = document.querySelector("[data-aiq]");
  if (ask) {
    var askT = document.getElementById("aiq-t");
    var askC = document.getElementById("aiq-c");
    var askSet = function () {
      var t = askT.value.trim() || askT.defaultValue;
      var c = askC.value.trim() || askC.defaultValue;
      /* Each link carries its own pattern: the question, or "#T #C" for the map. */
      ask.querySelectorAll("a[data-base]").forEach(function (a) {
        a.href = a.getAttribute("data-base") + encodeURIComponent(
          a.getAttribute("data-pat").replace("#T", t).replace("#C", c));
      });
    };
    askT.addEventListener("input", askSet);
    askC.addEventListener("input", askSet);
  }

  /* ---- the reviews in the hero -------------------------------------------
     Upgrades a column that already works. All four reviews ship as a plain
     list, so with scripting off the hero carries four stacked quotes and
     nothing is missing or broken. This turns them into one at a time, which
     is the only part that needs JS, and the dots are therefore the only part
     that ships hidden.

     NO aria-live. A region that announces itself every few seconds talks over
     whatever the reader is doing. The dots are real buttons with real names
     instead, and the rotation stops the moment anything inside is hovered or
     focused, so a reader who wants the next one asks for it.

     The dot's name comes from data-dot, not from this file. A string written
     here would ship in English on every translated page and check 35 could
     not see it, because it reads HTML. */
  var saysBox = document.querySelector("[data-says]");
  if (saysBox) {
    var slides = [].slice.call(saysBox.querySelectorAll(".say"));
    var dotsBox = saysBox.querySelector(".say-dots");
    if (slides.length > 1 && dotsBox) {
      var at = 0;
      var spin = null;
      /* Three separate reasons to be stopped, never one boolean. With a single
         flag the IntersectionObserver firing after a mouseenter restarted a
         rotator the reader had just paused by hovering it, because each caller
         was overwriting the other's answer. Each reason owns its own flag and
         sync() decides. */
      var inView = false;    /* scrolled to: it starts below the fold */
      var hovered = false;   /* pointer or keyboard focus is inside it */
      var picked = false;    /* a dot was pressed: that reader is reading */
      var tabHidden = false; /* the tab is in the background */
      var pattern = dotsBox.getAttribute("data-dot") || "";

      var dots = slides.map(function (li, n) {
        var b = document.createElement("button");
        b.type = "button";
        b.setAttribute("aria-label", pattern
          .replace("#N", n + 1).replace("#T", slides.length));
        b.addEventListener("click", function () {
          show(n);
          /* A reader who picked one is reading it, so stop for good. */
          picked = true;
          sync();
        });
        dotsBox.appendChild(b);
        return b;
      });

      var show = function (i) {
        at = (i + slides.length) % slides.length;
        /* data-off, not the hidden attribute: all four keep their place in the
           grid so the box stays the height of the longest and the form beside
           it never jumps. main.css turns data-off into visibility: hidden. */
        slides.forEach(function (li, n) {
          if (n === at) { li.removeAttribute("data-off"); }
          else { li.setAttribute("data-off", ""); }
        });
        dots.forEach(function (b, n) {
          b.setAttribute("aria-current", n === at ? "true" : "false");
        });
      };

      var sync = function () {
        var want = inView && !hovered && !picked && !tabHidden && !reduce;
        if (want && !spin) {
          spin = setInterval(function () { show(at + 1); }, 7000);
        }
        if (!want && spin) { clearInterval(spin); spin = null; }
      };

      /* Only now, with the script demonstrably running, does the column stop
         being four stacked quotes and the controls appear. */
      saysBox.classList.add("is-rotating");
      dotsBox.hidden = false;
      show(0);

      saysBox.addEventListener("mouseenter", function () { hovered = true; sync(); });
      saysBox.addEventListener("mouseleave", function () { hovered = false; sync(); });
      saysBox.addEventListener("focusin", function () { hovered = true; sync(); });
      saysBox.addEventListener("focusout", function () { hovered = false; sync(); });
      /* Same reason the clock stops: a backgrounded tab throttles timers
         anyway, and stopping means the first thing back is a full 7 seconds
         rather than whatever was left of one. */
      document.addEventListener("visibilitychange", function () {
        tabHidden = document.hidden;
        sync();
      });

      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (es) {
          inView = es[0].isIntersecting;
          sync();
        }, { threshold: 0 }).observe(saysBox);
      } else {
        inView = true;
        sync();
      }
    }
  }
  /* 2026-11-19: on a phone the home audit form now starts in the first screen,
     and the floating WhatsApp button sat on its website field. While that form
     is on screen at phone width, the button steps aside; the form carries its
     own WhatsApp link right under it. With no script the button simply stays,
     which is the finished state, and it comes back as soon as the form leaves
     the screen. */
  /* 2026-12-03: the same for the modules that carry their own action (the fresh
     review found the button sitting on them at 390px): the builders' WhatsApp
     buttons, the budget band's, the price steps and the assistants' links. */
  var waAway = document.querySelectorAll("#audit-form, .tb-go, .bd-go, .side-budget, .steps, .aiq-go, .hero-act");
  var waBtn = document.querySelector(".wa");
  if (waAway.length && waBtn && "IntersectionObserver" in window) {
    var waOn = [];
    var waIo = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var k = waOn.indexOf(e.target);
        if (e.isIntersecting && k < 0) waOn.push(e.target);
        if (!e.isIntersecting && k >= 0) waOn.splice(k, 1);
      });
      waBtn.classList.toggle("wa-away", waOn.length > 0 && window.innerWidth < 720);
    }, { threshold: 0 });
    Array.prototype.forEach.call(waAway, function (el) { waIo.observe(el); });
  }
})();
