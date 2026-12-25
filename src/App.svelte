<script>
  import content from './lib/content.json';
  import Header from './lib/components/Header.svelte';
  import Hero from './lib/components/Hero.svelte';
  import KeyStats from './lib/components/KeyStats.svelte';
  import AbstractPanel from './lib/components/AbstractPanel.svelte';
  import TocPanel from './lib/components/TocPanel.svelte';
  import TocList from './lib/components/TocList.svelte';
  import ArticleBody from './lib/components/ArticleBody.svelte';
  import References from './lib/components/References.svelte';
  import CitationCard from './lib/components/CitationCard.svelte';
  import Footer from './lib/components/Footer.svelte';
  import Icon from './lib/components/Icon.svelte';
  import { toast } from './lib/toast.svelte.js';

  const { meta, abstract, stats, blocks, toc, references, citation } = content;

  let theme = $state(document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light');
  let activeId = $state('abstrak');
  let progress = $state(0);
  let showTop = $state(false);
  let showFab = $state(false);
  let sheetOpen = $state(false);
  let sheetCloseBtn = $state(null);
  let tocFab = $state(null);

  function toggleTheme() {
    theme = theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = theme;
    try {
      localStorage.setItem('etika-theme', theme);
    } catch {
      // preferensi tema tidak tersimpan; abaikan
    }
  }

  function prefersReducedMotion() {
    return window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  function scrollToTop() {
    window.scrollTo({ top: 0, behavior: prefersReducedMotion() ? 'auto' : 'smooth' });
  }

  function openSheet() {
    sheetOpen = true;
  }

  function closeSheet(restoreFocus = true) {
    sheetOpen = false;
    if (restoreFocus) tocFab?.focus();
  }

  // Progres baca & visibilitas tombol kembali ke atas.
  $effect(() => {
    let ticking = false;

    const update = () => {
      ticking = false;
      const y = window.scrollY || window.pageYOffset || 0;
      showTop = y > 700;

      // Tombol daftar isi mengambang baru muncul saat ringkasan mulai terlihat,
      // agar tidak menutupi tombol aksi di hero.
      const abs = document.getElementById('abstrak');
      showFab = abs ? abs.getBoundingClientRect().top < window.innerHeight - 120 : y > 640;

      const el = document.getElementById('article-body');
      if (!el) return;
      const rect = el.getBoundingClientRect();
      const total = rect.height - window.innerHeight;
      let ratio;
      if (total > 0) ratio = -rect.top / total;
      else ratio = rect.bottom <= window.innerHeight ? 1 : 0;
      progress = Math.round(Math.min(1, Math.max(0, ratio)) * 100);
    };

    const onScroll = () => {
      if (!ticking) {
        ticking = true;
        requestAnimationFrame(update);
      }
    };

    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    update();

    return () => {
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('resize', onScroll);
    };
  });

  // Sorot bagian aktif pada daftar isi.
  $effect(() => {
    const els = Array.from(document.querySelectorAll('[data-toc-id]'));
    if (!els.length || typeof IntersectionObserver === 'undefined') return;

    const visible = new Set();
    const io = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) visible.add(entry.target);
          else visible.delete(entry.target);
        }
        const first = els.find((el) => visible.has(el));
        if (first?.dataset.tocId) activeId = first.dataset.tocId;
      },
      { rootMargin: '-96px 0px -62% 0px', threshold: 0 },
    );

    els.forEach((el) => io.observe(el));
    return () => io.disconnect();
  });

  // Laci daftar isi seluler: kunci scroll, fokus, Escape, dan tutup saat desktop.
  $effect(() => {
    document.body.classList.toggle('sheet-open', sheetOpen);
    if (!sheetOpen) return;

    sheetCloseBtn?.focus();
    const onKey = (event) => {
      if (event.key === 'Escape') closeSheet();
    };
    const mq = window.matchMedia('(min-width: 1120px)');
    const onBreakpoint = (event) => {
      if (event.matches) sheetOpen = false;
    };

    window.addEventListener('keydown', onKey);
    mq.addEventListener('change', onBreakpoint);
    return () => {
      window.removeEventListener('keydown', onKey);
      mq.removeEventListener('change', onBreakpoint);
    };
  });
</script>

<a class="skip-link" href="#konten">Lewati ke konten</a>

<div class="read-progress" aria-hidden="true">
  <span style:transform="scaleX({progress / 100})"></span>
</div>

<Header {theme} onToggleTheme={toggleTheme} />

<main id="konten" tabindex="-1">
  <Hero {meta} />
  <KeyStats {stats} />
  <AbstractPanel {abstract} {meta} />

  <section class="reading" aria-label="Isi artikel">
    <div class="container reading-grid">
      <aside class="toc-desktop" aria-label="Daftar isi dan progres baca">
        <TocPanel items={toc} {activeId} {progress} />
      </aside>

      <div class="article-col" id="article-body">
        <div class="article-bar">
          <p class="article-bar-label"><span class="bar-dot" aria-hidden="true"></span>Artikel Lengkap</p>
          <p class="article-bar-meta">
            ±{meta.readingMinutes} menit baca · {meta.bodyWords.toLocaleString('id-ID')} kata
          </p>
        </div>

        <ArticleBody {blocks} />
        <References {references} />
        <CitationCard {citation} {meta} />
      </div>
    </div>
  </section>
</main>

<Footer {meta} />

<!-- Kontrol mengambang untuk layar kecil -->
<button
  class="btn btn--primary toc-fab {showFab ? 'is-visible' : ''}"
  type="button"
  bind:this={tocFab}
  onclick={openSheet}
  aria-haspopup="dialog"
  aria-label="Buka daftar isi, {progress}% artikel dibaca"
  aria-hidden={showFab ? undefined : 'true'}
  tabindex={showFab ? 0 : -1}
>
  <Icon name="list" size={17} />
  Daftar Isi
  <span class="fab-pct">{progress}%</span>
</button>

<button
  class="back-top {showTop ? 'is-visible' : ''}"
  type="button"
  onclick={scrollToTop}
  aria-label="Kembali ke atas"
  title="Kembali ke atas"
  tabindex={showTop ? 0 : -1}
>
  <Icon name="arrow-up" size={19} />
</button>

{#if sheetOpen}
  <div class="sheet-root">
    <button
      class="sheet-backdrop"
      type="button"
      tabindex="-1"
      aria-label="Tutup daftar isi"
      onclick={() => closeSheet()}
    ></button>

    <div class="toc-sheet" role="dialog" aria-modal="true" aria-labelledby="toc-sheet-title">
      <div class="sheet-grip" aria-hidden="true"></div>
      <div class="sheet-head">
        <div>
          <p class="eyebrow">Navigasi</p>
          <h2 id="toc-sheet-title">Daftar Isi</h2>
        </div>
        <button
          class="btn btn--icon btn--outline btn--sm"
          type="button"
          bind:this={sheetCloseBtn}
          onclick={() => closeSheet()}
          aria-label="Tutup daftar isi"
        >
          <Icon name="x" size={18} />
        </button>
      </div>

      <div class="sheet-progress">
        <div class="sheet-bar" aria-hidden="true"><span style:width="{progress}%"></span></div>
        <p><b>{progress}%</b> dibaca · {toc.length} bagian</p>
      </div>

      <div class="sheet-scroll">
        <TocList
          items={toc}
          {activeId}
          onNavigate={() => closeSheet(false)}
          ariaLabel="Daftar isi artikel (seluler)"
        />
      </div>
    </div>
  </div>
{/if}

<div class="toast-region" aria-live="polite" aria-atomic="true">
  {#if toast.visible}
    <div class="toast {toast.tone === 'error' ? 'is-error' : ''}" role="status">
      <Icon name={toast.tone === 'error' ? 'info' : 'check-circle'} size={17} />
      <span>{toast.message}</span>
    </div>
  {/if}
</div>

<style>
  /* ---------- Progres baca di tepi atas ---------- */
  .read-progress {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    z-index: 80;
    height: 3px;
    pointer-events: none;
  }

  .read-progress span {
    display: block;
    height: 100%;
    background: linear-gradient(90deg, var(--brand) 0%, var(--accent) 100%);
    transform-origin: 0 50%;
    transition: transform 0.15s linear;
  }

  /* ---------- Area baca ---------- */
  .reading {
    padding: clamp(1.2rem, 3vw, 2rem) 0 clamp(1.5rem, 4vw, 3rem);
    background: var(--bg);
  }

  .reading-grid {
    display: grid;
    grid-template-columns: minmax(0, var(--article));
    justify-content: center;
    align-items: start;
    gap: clamp(2rem, 4vw, 4.5rem);
  }

  .toc-desktop {
    display: none;
  }

  .article-col {
    width: 100%;
    min-width: 0;
    max-width: var(--article);
    margin-inline: auto;
  }

  .article-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.3rem 1rem;
    margin-bottom: clamp(1.6rem, 4vw, 2.4rem);
    padding-bottom: 0.95rem;
    border-bottom: 1px solid var(--line);
  }

  .article-bar-label {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.13em;
    text-transform: uppercase;
    color: var(--ink-2);
  }

  .bar-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent);
  }

  .article-bar-meta {
    font-size: 0.76rem;
    font-weight: 500;
    font-variant-numeric: tabular-nums;
    color: var(--ink-3);
  }

  @media (min-width: 1120px) {
    .reading-grid {
      grid-template-columns: minmax(220px, 254px) minmax(0, var(--article));
    }

    .toc-desktop {
      display: block;
      position: sticky;
      top: calc(var(--header-h) + 20px);
      min-width: 0;
    }
  }

  /* ---------- Tombol daftar isi (layar kecil) ---------- */
  .toc-fab {
    position: fixed;
    left: 16px;
    bottom: 16px;
    z-index: 60;
    gap: 0.45rem;
    min-height: 2.75rem;
    padding: 0.72rem 1rem;
    font-size: 0.8rem;
    box-shadow: 0 16px 32px -12px rgba(8, 35, 29, 0.6);
    opacity: 0;
    visibility: hidden;
    transform: translateY(10px);
    transition:
      opacity 0.25s var(--ease),
      transform 0.25s var(--ease),
      visibility 0.25s,
      background-color 0.2s var(--ease);
  }

  .toc-fab.is-visible {
    opacity: 1;
    visibility: visible;
    transform: translateY(0);
  }

  .fab-pct {
    padding: 0.16rem 0.42rem;
    border-radius: var(--radius-full);
    background: color-mix(in srgb, var(--btn-fg) 16%, transparent);
    font-size: 0.66rem;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
  }

  @media (min-width: 1120px) {
    .toc-fab {
      display: none;
    }
  }

  /* ---------- Kembali ke atas ---------- */
  .back-top {
    position: fixed;
    right: 16px;
    bottom: 16px;
    z-index: 60;
    display: grid;
    place-items: center;
    width: 2.9rem;
    height: 2.9rem;
    border: 1px solid var(--line-2);
    border-radius: 50%;
    background: var(--surface);
    color: var(--ink);
    box-shadow: var(--shadow-md);
    opacity: 0;
    visibility: hidden;
    transform: translateY(10px);
    transition:
      opacity 0.25s var(--ease),
      transform 0.25s var(--ease),
      visibility 0.25s,
      background-color 0.2s var(--ease),
      color 0.2s var(--ease),
      border-color 0.2s var(--ease);
  }

  .back-top.is-visible {
    opacity: 1;
    visibility: visible;
    transform: translateY(0);
  }

  .back-top:hover {
    background: var(--btn-bg);
    border-color: var(--btn-bg);
    color: var(--btn-fg);
  }

  .back-top:focus-visible {
    outline: none;
    box-shadow: var(--focus);
  }

  @media (min-width: 1120px) {
    .back-top {
      right: 24px;
      bottom: 24px;
    }
  }

  /* ---------- Laci daftar isi seluler ---------- */
  .sheet-root {
    position: fixed;
    inset: 0;
    z-index: 95;
    display: flex;
    align-items: flex-end;
    justify-content: center;
  }

  .sheet-backdrop {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    background: rgba(5, 18, 14, 0.58);
    -webkit-backdrop-filter: blur(3px);
    backdrop-filter: blur(3px);
    cursor: default;
    animation: fadeIn 0.22s ease both;
  }

  .toc-sheet {
    position: relative;
    z-index: 1;
    display: flex;
    flex-direction: column;
    width: min(100%, 640px);
    max-height: 86dvh;
    padding: 0.7rem clamp(1rem, 4.5vw, 1.6rem) 1.25rem;
    border: 1px solid var(--line);
    border-bottom: 0;
    border-radius: 26px 26px 0 0;
    background: var(--surface);
    box-shadow: 0 -24px 60px -20px rgba(0, 0, 0, 0.5);
    animation: sheetIn 0.34s var(--ease) both;
  }

  .sheet-grip {
    flex: none;
    width: 42px;
    height: 4px;
    margin: 0 auto 0.85rem;
    border-radius: var(--radius-full);
    background: var(--line-2);
  }

  .sheet-head {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 1rem;
  }

  .sheet-head h2 {
    margin-top: 0.3rem;
    font-family: var(--font-serif);
    font-size: 1.65rem;
    font-weight: 600;
    line-height: 1.05;
    letter-spacing: -0.015em;
    color: var(--ink);
  }

  .sheet-progress {
    flex: none;
    margin-top: 0.95rem;
  }

  .sheet-bar {
    height: 4px;
    overflow: hidden;
    border-radius: var(--radius-full);
    background: var(--line);
  }

  .sheet-bar span {
    display: block;
    height: 100%;
    border-radius: inherit;
    background: linear-gradient(90deg, var(--brand), var(--accent));
    transition: width 0.2s linear;
  }

  .sheet-progress p {
    margin-top: 0.45rem;
    font-size: 0.75rem;
    font-variant-numeric: tabular-nums;
    color: var(--ink-3);
  }

  .sheet-progress b {
    font-weight: 700;
    color: var(--brand);
  }

  .sheet-scroll {
    min-height: 0;
    margin-top: 0.6rem;
    padding-right: 4px;
    overflow-y: auto;
    overscroll-behavior: contain;
    -webkit-overflow-scrolling: touch;
  }

  /* ---------- Toast ---------- */
  .toast-region {
    position: fixed;
    left: 50%;
    bottom: 84px;
    z-index: 120;
    width: max-content;
    max-width: min(92vw, 440px);
    transform: translateX(-50%);
    pointer-events: none;
  }

  .toast {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    padding: 0.72rem 1rem;
    border-radius: 16px;
    background: #13221d;
    color: #fffdf8;
    font-size: 0.82rem;
    font-weight: 500;
    line-height: 1.4;
    box-shadow: 0 22px 44px -16px rgba(0, 0, 0, 0.55);
    animation: toastIn 0.28s var(--ease) both;
  }

  .toast :global(svg) {
    color: #7bd4b9;
  }

  .toast.is-error :global(svg) {
    color: #f0b867;
  }

  :global([data-theme='dark']) .toast {
    background: #eef4f0;
    color: #0b1a16;
  }

  :global([data-theme='dark']) .toast :global(svg) {
    color: #0d5b4a;
  }

  @media (min-width: 1120px) {
    .toast-region {
      bottom: 26px;
    }
  }

  @keyframes fadeIn {
    from {
      opacity: 0;
    }
    to {
      opacity: 1;
    }
  }

  @keyframes sheetIn {
    from {
      opacity: 0.6;
      transform: translateY(48px);
    }
    to {
      opacity: 1;
      transform: translateY(0);
    }
  }

  @keyframes toastIn {
    from {
      opacity: 0;
      transform: translateY(10px) scale(0.96);
    }
    to {
      opacity: 1;
      transform: translateY(0) scale(1);
    }
  }
</style>
