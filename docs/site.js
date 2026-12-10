// LoreFoundry website: the latest version, the screenshot viewer and help search. No libraries.
(function () {
  "use strict";

  // Latest release, so the download panel never goes stale.
  var line = document.querySelector("[data-release]");
  if (line && window.fetch) {
    fetch("https://api.github.com/repos/databasedevil/lorefoundry-releases/releases/latest", { headers: { Accept: "application/vnd.github+json" } })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (rel) {
        if (!rel || !rel.tag_name) return;
        var when = new Date(rel.published_at).toLocaleDateString(undefined, { day: "numeric", month: "long", year: "numeric" });
        line.textContent = "";
        var a = document.createElement("a");
        a.href = rel.html_url; a.textContent = "Version " + rel.tag_name.replace(/^v/, "");
        line.appendChild(a);
        line.appendChild(document.createTextNode(" · released " + when));
      })
      .catch(function () {});
  }

  // Screenshots that aren't there yet show a labelled frame instead of a broken image.
  document.querySelectorAll(".shot img").forEach(function (img) {
    function missing() { img.closest(".shot").classList.add("is-missing"); }
    if (img.complete && img.naturalWidth === 0) missing();
    img.addEventListener("error", missing);
  });

  // Lightbox for the gallery.
  var box = document.querySelector(".lightbox");
  if (box && box.showModal) {
    var links = Array.prototype.slice.call(document.querySelectorAll("[data-lightbox]"));
    var big = box.querySelector("img"), cap = box.querySelector(".lightbox-caption"), at = 0;
    function show(i) {
      var shown = links.filter(function (l) { return !l.closest(".shot").classList.contains("is-missing"); });
      if (!shown.length) return;
      at = (i + shown.length) % shown.length;
      var link = shown[at];
      big.src = link.getAttribute("href");
      big.alt = link.querySelector("img").alt;
      cap.textContent = link.getAttribute("data-caption");
    }
    links.forEach(function (link) {
      link.addEventListener("click", function (e) {
        e.preventDefault();
        var shown = links.filter(function (l) { return !l.closest(".shot").classList.contains("is-missing"); });
        show(shown.indexOf(link));
        box.showModal();
      });
    });
    box.querySelectorAll("[data-step]").forEach(function (b) {
      b.addEventListener("click", function () { show(at + Number(b.getAttribute("data-step"))); });
    });
    box.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") show(at + 1);
      if (e.key === "ArrowLeft") show(at - 1);
    });
    box.addEventListener("click", function (e) { if (e.target === box) box.close(); });
  }

  // Help: search every topic, like F1 in the app, and mark the topic being read.
  var q = document.getElementById("help-q");
  if (q) {
    var topics = Array.prototype.slice.call(document.querySelectorAll(".topic"));
    var count = document.querySelector(".help-count"), none = document.querySelector(".help-none");
    var navLinks = {};
    document.querySelectorAll(".help-contents a").forEach(function (a) { navLinks[a.getAttribute("href").slice(1)] = a; });
    function filter() {
      var words = q.value.toLowerCase().split(/\s+/).filter(Boolean), shown = 0;
      topics.forEach(function (t) {
        var text = t.getAttribute("data-search");
        var ok = words.every(function (w) { return text.indexOf(w) !== -1; });
        t.hidden = !ok; if (ok) shown++;
        var link = navLinks[t.id];
        if (link) link.parentElement.classList.toggle("is-hidden", !ok);
      });
      document.querySelectorAll(".help-contents > ol > li").forEach(function (g) {
        g.hidden = !g.querySelector("li:not(.is-hidden)");
      });
      none.hidden = shown !== 0;
      count.textContent = words.length ? (shown === 1 ? "1 topic" : shown + " topics") + " match" + (shown === 1 ? "es" : "") : "";
    }
    q.addEventListener("input", filter);
    var params = new URLSearchParams(location.search);
    if (params.get("q")) { q.value = params.get("q"); filter(); }

    if ("IntersectionObserver" in window) {
      var current;
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (!en.isIntersecting) return;
          var link = navLinks[en.target.id];
          if (!link) return;
          if (current) current.classList.remove("is-current");
          current = link; link.classList.add("is-current");
        });
      }, { rootMargin: "-90px 0px -70% 0px" });
      topics.forEach(function (t) { io.observe(t); });
    }
  }
})();
