/* MADie — site behaviour. Quiet by design. */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* --- nav: condense on scroll ----------------------------------------- */
  var nav = document.querySelector('.nav');
  function onScroll() {
    if (!nav) return;
    nav.classList.toggle('is-scrolled', window.scrollY > 40);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* --- mobile menu ------------------------------------------------------ */
  var burger = document.querySelector('.nav__burger');
  var menu = document.querySelector('.navmenu');
  if (burger && menu) {
    var toggle = function (open) {
      var willOpen = open !== undefined ? open : !menu.classList.contains('open');
      menu.classList.toggle('open', willOpen);
      document.body.classList.toggle('menu-open', willOpen);
      burger.setAttribute('aria-expanded', String(willOpen));
    };
    burger.addEventListener('click', function () { toggle(); });
    menu.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { toggle(false); });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') toggle(false);
    });
  }

  /* --- reveal on scroll ------------------------------------------------- */
  var reveals = document.querySelectorAll('[data-reveal]');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.14, rootMargin: '0px 0px -8% 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* --- draw the hero signal once --------------------------------------- */
  var drawn = document.querySelector('.signal[data-draw]');
  if (drawn) {
    if (reduce) { drawn.classList.add('drawn'); }
    else { setTimeout(function () { drawn.classList.add('drawn'); }, 450); }
  }

  /* --- current year ----------------------------------------------------- */
  var yr = document.getElementById('year');
  if (yr) yr.textContent = new Date().getFullYear();

  /* --- hero data-network canvas ---------------------------------------- */
  /* Drifting nodes + proximity lines + a magenta pulse travelling an edge —
     an echo of the brain wireframe and the bolt. Off entirely under reduced
     motion, and paused when the tab is hidden. */
  (function heroNet() {
    var canvas = document.querySelector('.hero__net');
    if (!canvas || reduce) return;
    var ctx = canvas.getContext('2d');
    var host = canvas.parentElement;
    var nodes = [], pulses = [], raf, W, H, DPR = Math.min(window.devicePixelRatio || 1, 2);

    function size() {
      W = host.clientWidth; H = host.clientHeight;
      canvas.width = W * DPR; canvas.height = H * DPR;
      canvas.style.width = W + 'px'; canvas.style.height = H + 'px';
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
      var target = Math.round(Math.min(78, (W * H) / 16000));
      nodes = [];
      for (var i = 0; i < target; i++) {
        nodes.push({
          x: Math.random() * W, y: Math.random() * H,
          vx: (Math.random() - 0.5) * 0.22, vy: (Math.random() - 0.5) * 0.22,
          r: Math.random() * 1.4 + 0.6
        });
      }
    }
    function spawnPulse() {
      if (nodes.length < 2) return;
      var a = (Math.random() * nodes.length) | 0, b = (Math.random() * nodes.length) | 0;
      if (a === b) return;
      pulses.push({ a: a, b: b, t: 0, sp: 0.006 + Math.random() * 0.008 });
    }
    var DIST = 132;
    function frame() {
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < nodes.length; i++) {
        var n = nodes[i];
        n.x += n.vx; n.y += n.vy;
        if (n.x < 0 || n.x > W) n.vx *= -1;
        if (n.y < 0 || n.y > H) n.vy *= -1;
      }
      for (var i = 0; i < nodes.length; i++) {
        for (var j = i + 1; j < nodes.length; j++) {
          var dx = nodes[i].x - nodes[j].x, dy = nodes[i].y - nodes[j].y;
          var d = Math.sqrt(dx * dx + dy * dy);
          if (d < DIST) {
            ctx.globalAlpha = (1 - d / DIST) * 0.18;
            ctx.strokeStyle = '#C9AEE8';
            ctx.lineWidth = 1;
            ctx.beginPath(); ctx.moveTo(nodes[i].x, nodes[i].y); ctx.lineTo(nodes[j].x, nodes[j].y); ctx.stroke();
          }
        }
      }
      ctx.globalAlpha = 0.5;
      for (var i = 0; i < nodes.length; i++) {
        ctx.beginPath(); ctx.fillStyle = '#8744B5';
        ctx.arc(nodes[i].x, nodes[i].y, nodes[i].r, 0, 6.2832); ctx.fill();
      }
      for (var p = pulses.length - 1; p >= 0; p--) {
        var pu = pulses[p]; pu.t += pu.sp;
        if (pu.t >= 1) { pulses.splice(p, 1); continue; }
        var na = nodes[pu.a], nb = nodes[pu.b];
        if (!na || !nb) { pulses.splice(p, 1); continue; }
        var x = na.x + (nb.x - na.x) * pu.t, y = na.y + (nb.y - na.y) * pu.t;
        ctx.globalAlpha = Math.sin(pu.t * Math.PI);
        ctx.fillStyle = '#D6379E';
        ctx.beginPath(); ctx.arc(x, y, 2.2, 0, 6.2832); ctx.fill();
      }
      ctx.globalAlpha = 1;
      raf = requestAnimationFrame(frame);
    }
    size();
    window.addEventListener('resize', size, { passive: true });
    var pulseTimer = setInterval(function () { if (pulses.length < 4) spawnPulse(); }, 900);
    function start() { if (!raf) raf = requestAnimationFrame(frame); }
    function stop() { if (raf) { cancelAnimationFrame(raf); raf = null; } }
    document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
    start();
  })();

  /* --- scroll-driven rotation ([data-rotate]) -------------------------- */
  /* --- method progress rail fill --------------------------------------- */
  (function scrollMotion() {
    var rotors = [].slice.call(document.querySelectorAll('[data-rotate]'));
    var fill = document.querySelector('.stages__fill');
    var stages = document.querySelector('.stages');
    if ((!rotors.length && !fill) || reduce) return;
    var ticking = false;
    function update() {
      ticking = false;
      var vh = window.innerHeight;
      rotors.forEach(function (el) {
        var b = el.getBoundingClientRect();
        var prog = (vh - b.top) / (vh + b.height);           // 0..1 across viewport
        var deg = (prog - 0.5) * (parseFloat(el.dataset.rotate) || 60);
        el.style.transform = 'rotate(' + deg.toFixed(2) + 'deg)';
      });
      if (fill && stages) {
        var s = stages.getBoundingClientRect();
        var p = (vh * 0.85 - s.top) / s.height;
        p = Math.max(0, Math.min(1, p));
        fill.style.transform = 'scaleY(' + p.toFixed(3) + ')';
      }
    }
    window.addEventListener('scroll', function () {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    window.addEventListener('resize', update, { passive: true });
    update();
  })();

  /* --- contact form → Google Sheet ------------------------------------- */
  /* Paste your Google Apps Script Web App URL between the quotes below.
     Full setup steps are in SETUP-form-google-sheet.md. Until it's set, the
     form simulates a successful send so the page stays testable. */
  var FORM_ENDPOINT = '';

  var form = document.getElementById('enquiry');
  if (form) {
    var status = form.querySelector('.form__status');
    var val = function (n) { var el = form.elements[n]; return el ? String(el.value).trim() : ''; };

    var finish = function (btn, ok) {
      if (btn) btn.disabled = false;
      if (ok) {
        status.className = 'form__status ok';
        status.textContent = 'Thank you — your enquiry has reached us. We reply within one working day.';
        form.reset();
      } else {
        status.className = 'form__status err';
        status.textContent = 'Something went wrong. Please email hello@madie.co.za or call +27 79 696 1533.';
      }
    };

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      /* honeypot — real people leave it empty; bots fill everything */
      if (val('website')) { finish(null, true); form.reset(); return; }
      if (!form.checkValidity()) { form.reportValidity(); return; }

      var btn = form.querySelector('button[type="submit"]');
      status.className = 'form__status';
      status.textContent = 'Sending…';
      if (btn) btn.disabled = true;

      var payload = {
        name: val('name'), company: val('company'),
        email: val('email'), message: val('message'),
        page: location.href
      };

      if (!FORM_ENDPOINT) {
        console.warn('MADie: FORM_ENDPOINT is not set in site.js — simulating a successful send.');
        setTimeout(function () { finish(btn, true); }, 700);
        return;
      }

      /* text/plain keeps this a "simple" request, so the browser skips the CORS
         preflight that Apps Script's redirect would otherwise fail. */
      fetch(FORM_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify(payload)
      })
        .then(function (r) { return r.json().catch(function () { return { ok: r.ok }; }); })
        .then(function (res) { finish(btn, !!(res && res.ok)); })
        .catch(function () { finish(btn, false); });
    });
  }
})();
