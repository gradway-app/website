(function () {
  var root = document.documentElement, reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  root.classList.add("js");

  // Mobile menu
  var burger = document.getElementById("burger"), links = document.getElementById("links");
  if (burger && links) {
    burger.addEventListener("click", function () { var o = links.classList.toggle("open"); burger.setAttribute("aria-expanded", o ? "true" : "false"); });
    links.addEventListener("click", function (e) { if (e.target.tagName === "A") { links.classList.remove("open"); burger.setAttribute("aria-expanded", "false"); } });
  }

  // Reveal on scroll; anything on screen shows at once, and everything shows after 8 s as a safety net.
  var els = [].slice.call(document.querySelectorAll(".rv"));
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { threshold: 0.12 });
    els.forEach(function (el) { if (el.getBoundingClientRect().top < innerHeight * 0.9) el.classList.add("in"); else io.observe(el); });
    setTimeout(function () { els.forEach(function (el) { el.classList.add("in"); }); }, 8000);
  } else els.forEach(function (el) { el.classList.add("in"); });

  // Hero phone cycles through real app screens.
  var wrap = document.getElementById("slides");
  if (wrap) {
    var slides = [].slice.call(wrap.querySelectorAll(".slide")), dots = document.getElementById("dots"), pill = document.getElementById("pill"), cur = 0, timer = null, hold = false;
    slides.forEach(function (s, i) {
      var b = document.createElement("button"); b.type = "button"; b.setAttribute("aria-label", "Show " + s.dataset.label);
      b.addEventListener("click", function () { go(i); restart(); }); dots.appendChild(b);
    });
    var go = function (n) {
      slides[cur].classList.remove("on"); cur = n; slides[cur].classList.add("on");
      [].forEach.call(dots.children, function (d, i) { d.classList.toggle("on", i === cur); d.setAttribute("aria-current", i === cur ? "true" : "false"); });
      pill.textContent = slides[cur].dataset.label; pill.classList.remove("pop"); void pill.offsetWidth; if (!reduce) pill.classList.add("pop");
    };
    var restart = function () { clearInterval(timer); if (!reduce) timer = setInterval(function () { if (!hold && !document.hidden) go((cur + 1) % slides.length); }, 3600); };
    var stage = document.querySelector(".hero-stage");
    stage.addEventListener("mouseenter", function () { hold = true; }); stage.addEventListener("mouseleave", function () { hold = false; });
    go(0); restart();
  }
})();
