<script setup>
import { onBeforeUnmount, onMounted, ref } from "vue";

const navScrolled = ref(false);
const copied = ref(false);
const copyLabel = ref("Copy");

let scrollHandler;
let observer;
const cleanupRevealListeners = [];

const handleCopy = async () => {
  const cmd = "uv tool install untangle-nb";
  const succeed = () => {
    copied.value = true;
    copyLabel.value = "Copied";
    setTimeout(() => {
      copied.value = false;
      copyLabel.value = "Copy";
    }, 1600);
  };

  try {
    await navigator.clipboard.writeText(cmd);
    succeed();
  } catch {
    const el = document.createElement("textarea");
    el.value = cmd;
    document.body.appendChild(el);
    el.select();
    document.execCommand("copy");
    document.body.removeChild(el);
    succeed();
  }
};

onMounted(() => {
  scrollHandler = () => {
    navScrolled.value = window.scrollY > 8;
  };

  window.addEventListener("scroll", scrollHandler, { passive: true });
  scrollHandler();

  observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: "0px 0px -40px 0px" },
  );

  document.querySelectorAll(".reveal").forEach((el) => observer.observe(el));

  document.querySelectorAll('a[href^="#"]').forEach((a) => {
    const clickHandler = (e) => {
      const id = a.getAttribute("href");
      if (id && id.length > 1) {
        const target = document.querySelector(id);
        if (target) {
          e.preventDefault();
          target.scrollIntoView({ behavior: "smooth", block: "start" });
        }
      }
    };

    a.addEventListener("click", clickHandler);
    cleanupRevealListeners.push(() => a.removeEventListener("click", clickHandler));
  });
});

onBeforeUnmount(() => {
  if (scrollHandler) {
    window.removeEventListener("scroll", scrollHandler);
  }
  if (observer) {
    observer.disconnect();
  }
  cleanupRevealListeners.forEach((cleanup) => cleanup());
});
</script>

<template>
  <div>
    <div :class="['nav-wrap', { scrolled: navScrolled }]">
      <nav class="nav">
        <a href="#" class="nav-mark">
          <svg viewBox="0 0 60 60" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <g stroke="#14110E" stroke-width="2.4">
              <path d="M 8 30 C 11 16, 26 16, 26 30 C 26 44, 14 44, 14 30 C 14 22, 26 22, 30 30" stroke="#C8401D" />
              <line x1="30" y1="30" x2="52" y2="30" />
            </g>
            <circle cx="38" cy="30" r="2.4" fill="#14110E" />
            <circle cx="46" cy="30" r="2.4" fill="#14110E" />
            <circle cx="52" cy="30" r="2.4" fill="#14110E" />
          </svg>
          <span>unt<em>a</em>ngle</span>
        </a>
        <div class="nav-links">
          <a href="#features">Rules</a>
          <a href="#">Docs</a>
          <a href="#">GitHub</a>
          <a href="#">Changelog</a>
        </div>
        <div class="nav-cta">
          <span class="stars">2.4k</span>
          <a href="#install" class="install-btn">Install</a>
        </div>
      </nav>
    </div>

    <header class="hero" id="install">
      <div class="hero-text">
        <div class="eyebrow">A linter for Jupyter notebooks</div>
        <h1>
          <span class="line">Spot the <em>knots</em></span>
          <span class="line">that tangle your notebooks.</span>
        </h1>
        <p class="subhead">
          Find cycles, surface hidden state, and enforce a forward-only execution order — before you push, not after.
        </p>

        <div class="install">
          <div class="install-row">
            <div class="install-cmd"><span class="prompt">$</span> uv tool install <span class="pkg">untangle-nb</span></div>
            <button :class="['copy-btn', { copied }]" aria-label="Copy install command" @click="handleCopy">
              <svg class="check" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
                <rect x="3" y="3" width="9" height="9" />
                <path d="M6 6 H 13 V 13" />
              </svg>
              <span class="copy-label">{{ copyLabel }}</span>
            </button>
          </div>
        </div>
        <p class="install-alt">Or run it once without installing.</p>
      </div>

      <div class="hero-visual">
        <svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg" aria-label="Tangled thread resolving into a directed acyclic graph">
          <g fill="none" stroke="#C8401D" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">
            <path
              class="thread-tangle"
              d="
                M 50 110
                C 80 60, 150 130, 110 80
                C 80 50, 150 50, 130 110
                C 110 160, 60 90, 110 70
                C 165 50, 100 165, 160 130
                C 215 105, 140 50, 195 80
                C 220 92, 195 145, 220 145
                C 240 158, 240 175, 215 188"
            />
          </g>

          <g stroke="#14110E" stroke-width="2" fill="none" stroke-linecap="round">
            <line class="dag-edge" style="animation-delay: 2.3s" x1="215" y1="188" x2="265" y2="188" />
            <line class="dag-edge" style="animation-delay: 2.5s" x1="265" y1="188" x2="310" y2="232" />
            <line class="dag-edge" style="animation-delay: 2.6s" x1="265" y1="188" x2="310" y2="188" />
            <line class="dag-edge" style="animation-delay: 2.7s" x1="310" y1="232" x2="355" y2="232" />
            <line class="dag-edge" style="animation-delay: 2.8s" x1="310" y1="188" x2="355" y2="232" />
            <line class="dag-edge" style="animation-delay: 2.9s" x1="215" y1="188" x2="265" y2="252" />
            <line class="dag-edge" style="animation-delay: 3s" x1="265" y1="252" x2="310" y2="232" />
          </g>
          <g>
            <circle class="dag-node" style="animation-delay: 2.4s" cx="215" cy="188" r="6" fill="#14110E" />
            <circle class="dag-node" style="animation-delay: 2.6s" cx="265" cy="188" r="6" fill="#14110E" />
            <circle class="dag-node" style="animation-delay: 2.8s" cx="310" cy="188" r="6" fill="#14110E" />
            <circle class="dag-node" style="animation-delay: 2.9s" cx="310" cy="232" r="6" fill="#14110E" />
            <circle class="dag-node" style="animation-delay: 3s" cx="265" cy="252" r="6" fill="#14110E" />
            <circle class="dag-node terminal" style="animation-delay: 3.2s" cx="355" cy="232" r="6" fill="#C8401D" />
          </g>

          <g font-family="Fraunces, serif" font-style="italic" font-size="13" fill="#9A8F7F">
            <text x="50" y="220">before</text>
            <text x="320" y="280">after</text>
          </g>
          <g stroke="#9A8F7F" stroke-width="0.6">
            <line x1="50" y1="226" x2="100" y2="226" />
            <line x1="320" y1="286" x2="356" y2="286" />
          </g>

          <g fill="none" stroke="#D6CDB9" stroke-width="0.6">
            <line x1="20" y1="20" x2="20" y2="40" />
            <line x1="20" y1="20" x2="40" y2="20" />
            <line x1="380" y1="20" x2="380" y2="40" />
            <line x1="380" y1="20" x2="360" y2="20" />
            <line x1="20" y1="380" x2="20" y2="360" />
            <line x1="20" y1="380" x2="40" y2="380" />
            <line x1="380" y1="380" x2="380" y2="360" />
            <line x1="380" y1="380" x2="360" y2="380" />
          </g>
        </svg>
      </div>
    </header>

    <section class="features-section" id="features">
      <div class="container">
        <div class="section-head">
          <div class="num reveal">§ 01 / Rules</div>
          <h2 class="reveal d1">Three quiet <em>guarantees.</em></h2>
          <p class="lede reveal d2">
            Untangle has no opinions you did not sign up for. Every rule earns its place by catching a real class of bug — not a stylistic preference.
          </p>
        </div>

        <div class="features">
          <div class="feature reveal">
            <span class="feature-num">i.</span>
            <svg class="feature-icon" viewBox="0 0 56 56" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <g stroke="#14110E" stroke-width="2" fill="none">
                <line x1="8" y1="14" x2="26" y2="14" />
                <line x1="26" y1="14" x2="44" y2="28" />
                <line x1="8" y1="28" x2="26" y2="28" />
                <line x1="26" y1="28" x2="44" y2="42" />
                <line x1="8" y1="42" x2="26" y2="42" />
                <line x1="26" y1="42" x2="44" y2="28" />
              </g>
              <g fill="#14110E">
                <circle cx="8" cy="14" r="3" />
                <circle cx="26" cy="14" r="3" />
                <circle cx="8" cy="28" r="3" />
                <circle cx="26" cy="28" r="3" />
                <circle cx="8" cy="42" r="3" />
                <circle cx="26" cy="42" r="3" />
                <circle cx="44" cy="28" r="3" fill="#C8401D" />
                <circle cx="44" cy="42" r="3" />
              </g>
            </svg>
            <h3><em>DAG</em> enforcement</h3>
            <p>
              Every cell must read variables that came before it in the file. No forward references. No cycles. Verified by parsing the AST — your kernel
              never runs.
            </p>
            <ul class="rules">
              <li>F001 — undefined name</li>
              <li>F002 — read before write</li>
              <li>F003 — out-of-order execution</li>
            </ul>
          </div>

          <div class="feature reveal d1">
            <span class="feature-num">ii.</span>
            <svg class="feature-icon" viewBox="0 0 56 56" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <g stroke="#14110E" stroke-width="2" fill="none">
                <circle cx="28" cy="28" r="16" />
                <line x1="16" y1="16" x2="40" y2="40" stroke="#C8401D" stroke-width="2.6" />
              </g>
            </svg>
            <h3>Cycle <em>detection</em></h3>
            <p>
              If two cells depend on each other, Untangle finds the loop, draws it, and tells you which cell to move. Restart-and-run-all becomes a
              contract, not a hope.
            </p>
            <ul class="rules">
              <li>C001 — direct cycle</li>
              <li>C002 — transitive cycle</li>
              <li>C003 — self-reference across cells</li>
            </ul>
          </div>

          <div class="feature reveal d2">
            <span class="feature-num">iii.</span>
            <svg class="feature-icon" viewBox="0 0 56 56" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <g stroke="#14110E" stroke-width="2" fill="none">
                <rect x="10" y="10" width="36" height="9" />
                <rect x="10" y="23" width="36" height="9" />
                <rect x="10" y="36" width="36" height="9" />
                <line x1="10" y1="14.5" x2="16" y2="14.5" stroke="#C8401D" stroke-width="2.6" />
                <line x1="10" y1="27.5" x2="16" y2="27.5" stroke="#C8401D" stroke-width="2.6" />
                <line x1="10" y1="40.5" x2="16" y2="40.5" stroke="#C8401D" stroke-width="2.6" />
              </g>
            </svg>
            <h3>Hygiene <em>checks</em></h3>
            <p>
              Outputs cleared. Imports at the top. No <code style="font-family: var(--mono); font-size: 14px">!pip install</code> mid-file. All
              configurable, with reasonable defaults that stay out of your way.
            </p>
            <ul class="rules">
              <li>H001 — uncleared output</li>
              <li>H002 — late import</li>
              <li>H003 — shell install in cell</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <footer>
      <div class="footer-inner">
        <div>
          <a href="#" class="footer-mark">
            <svg viewBox="0 0 60 60" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <g stroke="#14110E" stroke-width="2.4">
                <path d="M 8 30 C 11 16, 26 16, 26 30 C 26 44, 14 44, 14 30 C 14 22, 26 22, 30 30" stroke="#C8401D" />
                <line x1="30" y1="30" x2="52" y2="30" />
              </g>
              <circle cx="38" cy="30" r="2.4" fill="#14110E" />
              <circle cx="46" cy="30" r="2.4" fill="#14110E" />
              <circle cx="52" cy="30" r="2.4" fill="#14110E" />
            </svg>
            <span>unt<em>a</em>ngle</span>
          </a>
          <p class="footer-tag">A linter for Jupyter notebooks. Built for people who care about the work.</p>
        </div>

        <div class="footer-col">
          <h5>Product</h5>
          <ul>
            <li><a href="#features">Rules</a></li>
            <li><a href="#">Pre-commit</a></li>
            <li><a href="#">VS Code</a></li>
            <li><a href="#">Changelog</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h5>Docs</h5>
          <ul>
            <li><a href="#">Quickstart</a></li>
            <li><a href="#">Configuration</a></li>
            <li><a href="#">Rule reference</a></li>
            <li><a href="#">CI integration</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h5>Community</h5>
          <ul>
            <li><a href="#">GitHub</a></li>
            <li><a href="#">Issues</a></li>
            <li><a href="#">Discussions</a></li>
            <li><a href="#">Contributing</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Untangle Project · MIT licensed</span>
        <span>Set in Fraunces, Instrument Sans, &amp; JetBrains Mono</span>
      </div>
    </footer>
  </div>
</template>

<style>
@import url("https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,300..900,0..100,0..1;1,9..144,300..900,0..100,0..1&family=Instrument+Sans:ital,wght@0,400..700;1,400..700&family=JetBrains+Mono:ital,wght@0,400..700;1,400..700&display=swap");

:root {
  --paper: #f4efe6;
  --paper-warm: #efe9dc;
  --paper-shadow: #e2dac6;
  --ink: #14110e;
  --ink-soft: #2a241d;
  --ink-mute: #6b6256;
  --ink-faint: #9a8f7f;
  --vermilion: #c8401d;
  --evergreen: #2d5f4e;
  --ochre: #c9a23a;
  --rule: #d6cdb9;

  --serif: "Fraunces", "Iowan Old Style", Georgia, serif;
  --sans: "Instrument Sans", system-ui, sans-serif;
  --mono: "JetBrains Mono", ui-monospace, monospace;

  --max: 1200px;
  --gutter: 56px;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html {
  scroll-behavior: smooth;
}

html,
body {
  background: var(--paper);
  color: var(--ink);
  font-family: var(--sans);
  font-size: 16px;
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
  overflow-x: hidden;
}

body::before {
  content: "";
  position: fixed;
  inset: 0;
  pointer-events: none;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0.08  0 0 0 0 0.06  0 0 0 0 0.05  0 0 0 0.05 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");
  z-index: 1000;
  mix-blend-mode: multiply;
  opacity: 0.6;
}

::selection {
  background: var(--vermilion);
  color: var(--paper);
}

a {
  color: inherit;
  text-decoration: none;
}

.label {
  font-family: var(--mono);
  font-size: 11px;
  font-weight: 500;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--ink-mute);
}

.eyebrow {
  font-family: var(--mono);
  font-size: 11px;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--vermilion);
  display: flex;
  align-items: center;
  gap: 14px;
}

.eyebrow::before {
  content: "";
  width: 36px;
  height: 1px;
  background: var(--vermilion);
}

h1,
h2,
h3,
h4 {
  font-family: var(--serif);
  font-weight: 400;
  letter-spacing: -0.025em;
  line-height: 1;
  font-variation-settings: "opsz" 144;
}

h1 em,
h2 em,
h3 em {
  font-style: italic;
  color: var(--vermilion);
  font-variation-settings: "opsz" 144, "WONK" 1, "SOFT" 50;
}

.nav-wrap {
  position: sticky;
  top: 0;
  z-index: 100;
  background: rgba(244, 239, 230, 0.86);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  border-bottom: 1px solid transparent;
  transition: border-color 200ms ease;
}

.nav-wrap.scrolled {
  border-bottom-color: var(--rule);
}

.nav {
  max-width: var(--max);
  margin: 0 auto;
  padding: 16px var(--gutter);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 32px;
}

.nav-mark {
  display: flex;
  align-items: center;
  gap: 10px;
}

.nav-mark svg {
  width: 30px;
  height: 30px;
  flex-shrink: 0;
}

.nav-mark span {
  font-family: var(--serif);
  font-size: 22px;
  font-weight: 500;
  letter-spacing: -0.025em;
}

.nav-mark span em {
  font-style: italic;
  color: var(--vermilion);
  font-variation-settings: "opsz" 144, "WONK" 1, "SOFT" 50;
}

.nav-links {
  display: flex;
  gap: 32px;
  font-family: var(--mono);
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.14em;
  color: var(--ink-mute);
}

.nav-links a {
  transition: color 150ms ease;
}

.nav-links a:hover {
  color: var(--vermilion);
}

.nav-cta {
  display: flex;
  align-items: center;
  gap: 12px;
}

.nav-cta .stars {
  font-family: var(--mono);
  font-size: 11px;
  color: var(--ink-mute);
  letter-spacing: 0.04em;
  display: flex;
  align-items: center;
  gap: 6px;
}

.nav-cta .stars::before {
  content: "★";
  color: var(--ochre);
}

.nav-cta .install-btn {
  font-family: var(--mono);
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.14em;
  background: var(--ink);
  color: var(--paper);
  padding: 10px 18px;
  transition: background 150ms ease;
}

.nav-cta .install-btn:hover {
  background: var(--vermilion);
}

.hero {
  max-width: var(--max);
  margin: 0 auto;
  padding: 88px var(--gutter) 144px;
  display: grid;
  grid-template-columns: 1.05fr 1fr;
  gap: 64px;
  align-items: center;
  position: relative;
}

.hero-text .eyebrow {
  margin-bottom: 28px;
}

.hero-text h1 {
  font-size: clamp(48px, 6.4vw, 96px);
  margin-bottom: 32px;
}

.hero-text h1 .line {
  display: block;
}

.hero-text .subhead {
  font-family: var(--serif);
  font-style: italic;
  font-weight: 300;
  font-size: clamp(19px, 2vw, 24px);
  line-height: 1.4;
  color: var(--ink-soft);
  max-width: 520px;
  margin-bottom: 40px;
  font-variation-settings: "opsz" 144;
}

.install {
  background: var(--ink);
  color: var(--paper);
  padding: 4px;
  max-width: 520px;
  margin-bottom: 12px;
  position: relative;
}

.install-row {
  display: flex;
  align-items: stretch;
}

.install-cmd {
  flex: 1;
  padding: 18px 20px;
  font-family: var(--mono);
  font-size: 14px;
  line-height: 1.4;
  display: flex;
  align-items: center;
  gap: 12px;
  color: var(--paper);
  overflow-x: auto;
  white-space: nowrap;
}

.install-cmd .prompt {
  color: var(--vermilion);
  user-select: none;
}

.install-cmd .pkg {
  color: var(--ochre);
}

.copy-btn {
  background: transparent;
  border: 1px solid #2a241d;
  border-left: none;
  color: var(--ink-faint);
  font-family: var(--mono);
  font-size: 10px;
  text-transform: uppercase;
  letter-spacing: 0.16em;
  padding: 0 22px;
  cursor: pointer;
  transition: color 150ms ease, background 150ms ease;
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}

.copy-btn:hover {
  color: var(--paper);
  background: rgba(200, 64, 29, 0.12);
}

.copy-btn.copied {
  color: var(--evergreen);
}

.copy-btn .check {
  width: 12px;
  height: 12px;
  transition: transform 200ms ease;
}

.install-alt {
  font-family: var(--mono);
  font-size: 11px;
  color: var(--ink-mute);
  letter-spacing: 0.04em;
  margin-top: 16px;
  max-width: 520px;
}

.install-alt code {
  color: var(--ink-soft);
  background: var(--paper-shadow);
  padding: 2px 8px;
  border-radius: 1px;
}

.hero-visual {
  aspect-ratio: 1;
  position: relative;
  width: 100%;
  max-width: 520px;
  justify-self: end;
}

.hero-visual svg {
  width: 100%;
  height: 100%;
}

.thread-tangle {
  stroke-dasharray: 1400;
  stroke-dashoffset: 1400;
  animation: drawThread 2.2s cubic-bezier(0.65, 0, 0.35, 1) 0.3s forwards;
}

.dag-edge {
  stroke-dasharray: 100;
  stroke-dashoffset: 100;
  animation: drawEdge 0.5s ease-out forwards;
}

.dag-node {
  opacity: 0;
  animation: fadeNode 0.4s ease-out forwards;
  transform-origin: center;
}

.dag-node.terminal {
  animation: fadeNode 0.4s ease-out forwards, pulseTerminal 3s ease-in-out 4s infinite;
}

@keyframes drawThread {
  to {
    stroke-dashoffset: 0;
  }
}

@keyframes drawEdge {
  to {
    stroke-dashoffset: 0;
  }
}

@keyframes fadeNode {
  from {
    opacity: 0;
    transform: scale(0.4);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

@keyframes pulseTerminal {
  0%,
  100% {
    transform: scale(1);
  }
  50% {
    transform: scale(1.35);
  }
}

.hero-text > * {
  opacity: 0;
  transform: translateY(12px);
  animation: heroIn 800ms cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

.hero-text > *:nth-child(1) {
  animation-delay: 100ms;
}

.hero-text > *:nth-child(2) {
  animation-delay: 200ms;
}

.hero-text > *:nth-child(3) {
  animation-delay: 300ms;
}

.hero-text > *:nth-child(4) {
  animation-delay: 400ms;
}

.hero-text > *:nth-child(5) {
  animation-delay: 500ms;
}

@keyframes heroIn {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

section.features-section {
  padding: 120px 0 140px;
  border-top: 1px solid var(--rule);
  background: var(--paper-warm);
  border-bottom: 1px solid var(--rule);
}

.container {
  max-width: var(--max);
  margin: 0 auto;
  padding: 0 var(--gutter);
}

.section-head {
  display: grid;
  grid-template-columns: 200px 1fr;
  gap: 64px;
  margin-bottom: 80px;
  align-items: baseline;
}

.section-head .num {
  font-family: var(--serif);
  font-size: 14px;
  color: var(--vermilion);
  font-style: italic;
  font-variation-settings: "opsz" 14, "WONK" 1;
}

.section-head h2 {
  font-size: clamp(40px, 5.5vw, 64px);
  max-width: 820px;
}

.section-head .lede {
  grid-column: 2;
  margin-top: 20px;
  font-family: var(--serif);
  font-style: italic;
  font-weight: 300;
  font-size: 19px;
  line-height: 1.5;
  color: var(--ink-soft);
  max-width: 620px;
  font-variation-settings: "opsz" 144;
}

.features {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  border-top: 1px solid var(--rule);
}

.feature {
  padding: 52px 32px 52px 0;
  border-right: 1px solid var(--rule);
  position: relative;
}

.feature:last-child {
  border-right: none;
  padding-right: 0;
}

.feature:not(:first-child) {
  padding-left: 32px;
}

.feature-num {
  font-family: var(--serif);
  font-style: italic;
  font-size: 14px;
  color: var(--vermilion);
  margin-bottom: 24px;
  display: block;
  font-variation-settings: "opsz" 14, "WONK" 1;
}

.feature-icon {
  width: 56px;
  height: 56px;
  margin-bottom: 28px;
}

.feature h3 {
  font-size: 30px;
  margin-bottom: 14px;
}

.feature p {
  font-family: var(--serif);
  font-size: 16px;
  color: var(--ink-soft);
  line-height: 1.55;
  margin-bottom: 20px;
  font-variation-settings: "opsz" 14;
}

.feature .rules {
  list-style: none;
  border-top: 1px solid var(--rule);
  padding-top: 18px;
}

.feature .rules li {
  display: flex;
  gap: 10px;
  align-items: baseline;
  font-family: var(--mono);
  font-size: 11px;
  color: var(--ink-mute);
  line-height: 1.6;
  padding: 4px 0;
}

.feature .rules li::before {
  content: "—";
  color: var(--vermilion);
  flex-shrink: 0;
}

footer {
  padding: 56px 0 32px;
  background: var(--paper);
}

.footer-inner {
  max-width: var(--max);
  margin: 0 auto;
  padding: 0 var(--gutter);
  display: grid;
  grid-template-columns: 1.4fr 1fr 1fr 1fr;
  gap: 48px;
  margin-bottom: 56px;
}

.footer-mark {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 16px;
}

.footer-mark svg {
  width: 28px;
  height: 28px;
}

.footer-mark span {
  font-family: var(--serif);
  font-size: 22px;
  font-weight: 500;
  letter-spacing: -0.025em;
}

.footer-mark span em {
  font-style: italic;
  color: var(--vermilion);
  font-variation-settings: "opsz" 144, "WONK" 1, "SOFT" 50;
}

.footer-tag {
  font-family: var(--serif);
  font-style: italic;
  font-size: 14px;
  color: var(--ink-mute);
  line-height: 1.5;
  max-width: 280px;
  font-variation-settings: "opsz" 14;
}

.footer-col h5 {
  font-family: var(--mono);
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.16em;
  color: var(--ink-mute);
  margin-bottom: 16px;
  font-weight: 500;
}

.footer-col ul {
  list-style: none;
}

.footer-col li {
  font-family: var(--sans);
  font-size: 14px;
  line-height: 2;
  color: var(--ink-soft);
}

.footer-col a:hover {
  color: var(--vermilion);
}

.footer-bottom {
  max-width: var(--max);
  margin: 0 auto;
  padding: 24px var(--gutter) 0;
  border-top: 1px solid var(--rule);
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 16px;
  font-family: var(--mono);
  font-size: 11px;
  color: var(--ink-mute);
  letter-spacing: 0.04em;
}

.reveal {
  opacity: 0;
  transform: translateY(16px);
  transition: opacity 700ms ease, transform 700ms ease;
}

.reveal.in {
  opacity: 1;
  transform: translateY(0);
}

.reveal.d1 {
  transition-delay: 80ms;
}

.reveal.d2 {
  transition-delay: 160ms;
}

.reveal.d3 {
  transition-delay: 240ms;
}

@media (max-width: 920px) {
  :root {
    --gutter: 28px;
  }

  .nav-links {
    display: none;
  }

  .nav-cta .stars {
    display: none;
  }

  .hero {
    grid-template-columns: 1fr;
    gap: 48px;
    padding: 48px var(--gutter) 96px;
  }

  .hero-visual {
    justify-self: start;
    max-width: 380px;
  }

  .section-head {
    grid-template-columns: 1fr;
    gap: 16px;
    margin-bottom: 56px;
  }

  .section-head .lede {
    grid-column: 1;
    max-width: 100%;
  }

  .features {
    grid-template-columns: 1fr;
    border-top: none;
  }

  .feature {
    border-right: none;
    border-top: 1px solid var(--rule);
    padding: 44px 0 !important;
  }

  .footer-inner {
    grid-template-columns: 1fr 1fr;
    gap: 32px;
  }

  .footer-mark + .footer-tag {
    grid-column: span 2;
  }
}

@media (max-width: 520px) {
  section.features-section {
    padding: 80px 0 96px;
  }

  .install {
    max-width: 100%;
  }

  .install-cmd {
    font-size: 13px;
    padding: 16px;
  }

  .copy-btn {
    padding: 0 16px;
  }

  .footer-inner {
    grid-template-columns: 1fr;
  }
}
</style>
