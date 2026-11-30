// bylta.app: theme toggle, reading progress, scroll reveals, the snow/rain hero, and
// "try it": a small port of Bylta's decision model (expected discomfort over scenarios).
// Everything on the page works without JavaScript; this only adds to it.
(() => {
  const root = document.documentElement;
  root.classList.add("js");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const sv = root.lang.startsWith("sv");

  // ---- theme ----
  const btn = document.querySelector("[data-theme-toggle]");
  btn?.addEventListener("click", () => {
    const dark = root.dataset.colorScheme ? root.dataset.colorScheme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
    root.dataset.colorScheme = dark ? "light" : "dark";
    try { localStorage.setItem("bylta-theme", root.dataset.colorScheme); } catch (e) {}
  });

  // ---- reading progress ----
  const bar = document.querySelector(".read-progress");
  if (bar) {
    const upd = () => {
      const h = document.documentElement.scrollHeight - innerHeight;
      bar.style.setProperty("--p", h > 0 ? Math.min(1, scrollY / h) : 0);
    };
    addEventListener("scroll", upd, { passive: true }); upd();
  }

  // ---- reveals ----
  const io = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
  }), { rootMargin: "0px 0px -8% 0px" });
  document.querySelectorAll(".reveal").forEach((el) => io.observe(el));

  // ---- hero: snow on the left, rain on the right (the split beanie) ----
  const cv = document.querySelector(".hero-canvas");
  if (cv && !reduce) {
    const ctx = cv.getContext("2d");
    let w, h, dpr, parts = [], running = true;
    const resize = () => {
      dpr = Math.min(devicePixelRatio || 1, 2);
      w = cv.clientWidth; h = cv.clientHeight;
      cv.width = w * dpr; cv.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = Math.round(w * h / 9000);
      parts = Array.from({ length: n }, () => spawn(true));
    };
    const spawn = (any) => {
      const x = Math.random() * w, snow = x < w / 2;
      return { x, y: any ? Math.random() * h : -10, snow,
               v: snow ? 0.35 + Math.random() * 0.6 : 5 + Math.random() * 4,
               r: snow ? 1 + Math.random() * 2.2 : 9 + Math.random() * 9,
               ph: Math.random() * 6.28 };
    };
    const tick = (t) => {
      if (!running) return;
      ctx.clearRect(0, 0, w, h);
      for (const p of parts) {
        p.y += p.v;
        if (p.snow) {
          p.x += Math.sin(t / 1400 + p.ph) * 0.35;
          ctx.fillStyle = "rgba(220,230,250,.55)";
          ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill();
        } else {
          ctx.strokeStyle = "rgba(136,196,187,.35)"; ctx.lineWidth = 1.2;
          ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(p.x - 1.5, p.y + p.r); ctx.stroke();
        }
        if (p.y > h + 20) Object.assign(p, spawn(false));
      }
      requestAnimationFrame(tick);
    };
    resize(); addEventListener("resize", resize);
    new IntersectionObserver(([e]) => { const was = running; running = e.isIntersecting; if (running && !was) requestAnimationFrame(tick); }).observe(cv);
    requestAnimationFrame(tick);
  }

  // ---- try it: Bylta's decision, in miniature ----
  const form = document.querySelector("[data-try]");
  if (!form) return;
  const O = {
    winterOverall: { sv: "Vinteroverall", en: "Winter overall", ico: "❄️", grad: ["#5873a8", "#4e5791"], band: [-40, 1], wet: 1 },
    linedRainGear: { sv: "Fodrade galonkläder", en: "Lined rain gear", ico: "☂️", grad: ["#3f8a84", "#386f8f"], band: [0, 10], wet: 0 },
    rainGear: { sv: "Galonkläder", en: "Rain gear", ico: "🌧️", grad: ["#4a86a3", "#3f8c96"], band: [6, 18], wet: 0 },
    softshell: { sv: "Skaljacka + skalbyxor", en: "Softshell set", ico: "🌬️", grad: ["#6b7f95", "#56708a"], band: [5, 15], wet: .45 },
    lightJacket: { sv: "Tunn jacka", en: "Light jacket", ico: "🍃", grad: ["#6e8f6a", "#5b7e63"], band: [12, 21], wet: .9 },
    noJacket: { sv: "Ingen jacka", en: "No jacket", ico: "☀️", grad: ["#b08a55", "#9a7550"], band: [18, 45], wet: .8 },
  };
  const keys = Object.keys(O);
  const logistic = (x) => 1 / (1 + Math.exp(-x));
  const windChill = (t, ms) => { const v = ms * 3.6; if (t > 10 || v < 4.8) return t; const k = Math.pow(v, .16); return Math.min(t, 13.12 + .6215 * t - 11.37 * k + .3965 * t * k); };
  const thermal = (o, e) => {
    if (o === "winterOverall") return Math.max(0, e - 1) * .6;
    if (o === "linedRainGear") return Math.max(0, Math.min(0 - e, 5)) * .6 + Math.max(0, -5 - e) * 1.5 + Math.max(0, e - 10) * .4 + Math.max(0, e - 4) * .12;
    if (o === "rainGear") return Math.max(0, 6 - e) * .8 + Math.max(0, e - 18) * .4 + Math.max(0, e - 4) * .08;
    const [lo, hi] = O[o].band; return Math.max(0, lo - e) * .7 + Math.max(0, e - hi) * .4;
  };
  const wetHarm = (e) => Math.min(1, Math.max(.25, (22 - e) / 12));
  const GH = [[-2.0201828705, .0199532421], [-.9585724646, .3936193232], [0, .9453087205], [.9585724646, .3936193232], [2.0201828705, .0199532421]]
    .map(([x, w]) => [x, w / Math.sqrt(Math.PI)]);
  const fmt = (t) => (t > 0 ? "+" : t < 0 ? "−" : "") + Math.abs(Math.round(t)) + " °C";

  const run = () => {
    const T = +form.temp.value, P = +form.rain.value / 100, wind = +form.wind.value, mu = +form.child.value;
    form.querySelector("[for=temp] output").textContent = fmt(T);
    form.querySelector("[for=rain] output").textContent = Math.round(P * 100) + " %";
    form.querySelector("[for=wind] output").textContent = wind + " m/s";
    form.querySelector("[for=child] output").textContent = mu === 0 ? (sv ? "Som de flesta" : "Like most kids") : (mu > 0 ? (sv ? "Går varmt " : "Runs warm ") : (sv ? "Fryser lätt " : "Runs cold ")) + (mu ? fmt(mu) : "");

    const feels = windChill(T, wind * .7), e0 = feels + mu;
    const pLiq = logistic(((T - .6) - .6) / .4);
    const pA = Math.min(1, P * .85 * (pLiq + (1 - pLiq) * (T > -.5 ? .6 : .1)));
    const pG = T > .5 ? logistic(-2 + 3.2 * P) : .05;
    const pD = 1 - (1 - pA) * (1 - pG);
    const sigma = Math.sqrt(1.5 * 1.5 + 1);
    const scen = [];
    for (const [x, w] of GH) { const th = mu + Math.SQRT2 * sigma * x; scen.push([w * pD, th, true], [w * (1 - pD), th, false]); }
    const cost = (o, th, wet) => { const e = feels + th; let c = 2 * thermal(o, e); if (wet && pD > 0) c += 2 * (5 * Math.min(1, pA / pD) + 4 * Math.min(1, pG / pD)) * O[o].wet * wetHarm(e); return c; };
    const share = Object.fromEntries(keys.map((k) => [k, 0]));
    const exp = Object.fromEntries(keys.map((k) => [k, 0]));
    for (const [w, th, wet] of scen) {
      let best = keys[0], bc = Infinity;
      for (const k of keys) { const c = cost(k, th, wet); exp[k] += w * c; if (c < bc) { bc = c; best = k; } }
      share[best] += w;
    }
    const ranked = [...keys].sort((a, b) => exp[a] - exp[b]);
    let pick, why;
    if ((pA >= .5 || pD >= .5) && e0 < 16) {
      pick = e0 >= 6 ? "rainGear" : "linedRainGear";
      why = sv ? `Regn eller blöt mark (${Math.round(pD * 100)} % risk att bli blöt) och ${fmt(feels)} i känslan: galon, med ull under.` : `Rain or wet ground (${Math.round(pD * 100)} % chance of getting wet) at ${fmt(feels)} feels-like: rain gear, wool underneath.`;
    } else if (T + mu <= -2 && pD <= .2 && pLiq < .3) {
      pick = "winterOverall";
      why = sv ? `Kallt och torrt (${fmt(T)}): vinteroverall.` : `Cold and dry (${fmt(T)}): winter overall.`;
    } else {
      pick = ranked[0];
      why = e0 >= 5
        ? (sv ? "Milt: appen väger plaggen mot varandra och packar bara det andra setet om scenarierna kräver det." : "Mild: the app weighs the outfits against each other and only packs the other set if the scenarios call for it.")
        : (sv ? "Gränsfall runt noll: valet görs på förväntat obehag, och det andra setet åker alltid med i väskan." : "Borderline around zero: chosen by expected discomfort, and the other set always goes in the bag.");
    }
    if (wind >= 6 && T < 10) why += sv ? ` Blåsigt: känns som ${fmt(feels)} i barnhöjd.` : ` Windy: feels like ${fmt(feels)} at child height.`;

    const o = O[pick], conf = share[pick];
    const card = document.querySelector("[data-try-card]");
    card.querySelector(".card-icon").style.background = `linear-gradient(135deg, ${o.grad[0]}, ${o.grad[1]})`;
    card.querySelector(".card-icon").textContent = o.ico;
    card.querySelector(".card-title").textContent = sv ? o.sv : o.en;
    const ring = card.querySelector(".ring .fg"), C = 2 * Math.PI * 22;
    ring.style.strokeDasharray = C; ring.style.strokeDashoffset = C * (1 - conf);
    card.querySelector(".ring text").textContent = Math.round(conf * 100) + "%";
    const rows = keys.filter((k) => share[k] >= .005).sort((a, b) => share[b] - share[a]).slice(0, 4);
    card.querySelector(".posterior-rows").innerHTML = rows.map((k) =>
      `<div class="prow${k === pick ? " top" : ""}"><span>${sv ? O[k].sv : O[k].en}</span><i><b style="width:${(share[k] * 100).toFixed(1)}%"></b></i><span>${Math.round(share[k] * 100)} %</span></div>`).join("");
    card.querySelector(".why").textContent = why;
  };
  form.addEventListener("input", run);
  run();
})();
