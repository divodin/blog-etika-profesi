<script>
  import Icon from './Icon.svelte';
  import { site, mainNav } from '../site.js';

  let { theme = 'light', onToggleTheme = () => {} } = $props();

  let scrolled = $state(false);
  let menuOpen = $state(false);

  function onScroll() {
    scrolled = window.scrollY > 6;
  }

  function onKeydown(event) {
    if (event.key === 'Escape' && menuOpen) menuOpen = false;
  }

  function closeMenu() {
    menuOpen = false;
  }

  $effect(() => {
    document.body.classList.toggle('menu-open', menuOpen);
  });
</script>

<svelte:window onscroll={onScroll} onkeydown={onKeydown} />

<header class="site-header {scrolled ? 'scrolled' : ''}">
  <div class="container header-inner">
    <a class="brand" href="#top" aria-label="{site.name} — kembali ke atas" onclick={closeMenu}>
      <span class="brand-mark"><Icon name="shield" size={20} /></span>
      <span class="brand-text">
        <span class="brand-name">{site.name}</span>
        <span class="brand-tag">{site.tagline}</span>
      </span>
    </a>

    <nav class="desktop-nav" aria-label="Navigasi utama">
      {#each mainNav as item (item.href)}
        <a href={item.href}>{item.label}</a>
      {/each}
    </nav>

    <div class="header-actions">
      <button
        class="btn btn--icon btn--outline theme-btn"
        type="button"
        onclick={onToggleTheme}
        aria-label={theme === 'dark' ? 'Gunakan tema terang' : 'Gunakan tema gelap'}
        title={theme === 'dark' ? 'Tema terang' : 'Tema gelap'}
      >
        <Icon name={theme === 'dark' ? 'sun' : 'moon'} size={18} />
      </button>

      <a class="btn btn--primary btn--sm header-cta" href="#pendahuluan">
        <Icon name="book-open" size={16} />
        Baca Artikel
      </a>

      <button
        class="btn btn--icon btn--outline menu-btn"
        type="button"
        onclick={() => (menuOpen = !menuOpen)}
        aria-expanded={menuOpen}
        aria-controls="menu-mobile"
        aria-label={menuOpen ? 'Tutup menu' : 'Buka menu'}
      >
        <Icon name={menuOpen ? 'x' : 'menu'} size={20} />
      </button>
    </div>
  </div>
</header>

{#if menuOpen}
  <button class="menu-backdrop" type="button" tabindex="-1" aria-label="Tutup menu" onclick={closeMenu}></button>
  <nav id="menu-mobile" class="menu-panel" aria-label="Navigasi seluler">
    <p class="menu-title">Navigasi</p>
    <ol class="menu-list">
      {#each mainNav as item, i (item.href)}
        <li>
          <a href={item.href} onclick={closeMenu}>
            <span class="menu-index">{String(i + 1).padStart(2, '0')}</span>
            <span class="menu-label">{item.label}</span>
            <Icon name="arrow-right" size={17} />
          </a>
        </li>
      {/each}
    </ol>
    <div class="menu-cta">
      <a class="btn btn--primary" href="#pendahuluan" onclick={closeMenu}>
        <Icon name="book-open" size={17} />
        Mulai Membaca
      </a>
      <a class="btn btn--outline" href="#daftar-pustaka" onclick={closeMenu}>
        <Icon name="file-text" size={17} />
        Daftar Pustaka
      </a>
    </div>
  </nav>
{/if}

<style>
  .site-header {
    position: fixed;
    inset: 0 0 auto 0;
    z-index: 70;
    height: var(--header-h);
    display: flex;
    align-items: center;
    background: var(--bg);
    border-bottom: 1px solid transparent;
    transition:
      background-color 0.3s var(--ease),
      border-color 0.3s var(--ease),
      box-shadow 0.3s var(--ease);
  }

  @supports (background: color-mix(in srgb, red 50%, transparent)) {
    .site-header {
      background: color-mix(in srgb, var(--bg) 82%, transparent);
      -webkit-backdrop-filter: saturate(1.4) blur(14px);
      backdrop-filter: saturate(1.4) blur(14px);
    }

    .site-header.scrolled {
      background: color-mix(in srgb, var(--bg) 94%, transparent);
    }
  }

  .site-header.scrolled {
    border-bottom-color: var(--line);
    box-shadow: 0 8px 28px -22px rgba(8, 35, 29, 0.45);
  }

  .header-inner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.25rem;
  }

  .brand {
    display: inline-flex;
    align-items: center;
    gap: 0.7rem;
    flex: none;
    border-radius: var(--radius-sm);
  }

  .brand-mark {
    display: grid;
    place-items: center;
    width: 2.4rem;
    height: 2.4rem;
    border-radius: 13px;
    background: var(--btn-bg);
    color: var(--btn-fg);
    box-shadow: 0 8px 16px -10px rgba(8, 63, 51, 0.7);
    transition: transform 0.25s var(--ease);
  }

  .brand:hover .brand-mark {
    transform: rotate(-4deg) scale(1.04);
  }

  .brand-text {
    display: flex;
    flex-direction: column;
    line-height: 1;
  }

  .brand-name {
    font-family: var(--font-serif);
    font-size: 1.24rem;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--ink);
  }

  .brand-tag {
    margin-top: 0.24rem;
    font-size: 0.62rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--ink-3);
  }

  .desktop-nav {
    display: flex;
    align-items: center;
    gap: clamp(0.9rem, 2vw, 1.8rem);
  }

  .desktop-nav a {
    position: relative;
    padding: 0.4rem 0.05rem;
    font-size: 0.875rem;
    font-weight: 500;
    color: var(--ink-2);
    border-radius: 4px;
    transition: color 0.2s var(--ease);
  }

  .desktop-nav a::after {
    content: '';
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0.05rem;
    height: 2px;
    border-radius: 2px;
    background: var(--brand);
    transform: scaleX(0);
    transform-origin: left center;
    transition: transform 0.25s var(--ease);
  }

  .desktop-nav a:hover {
    color: var(--ink);
  }

  .desktop-nav a:hover::after {
    transform: scaleX(1);
  }

  .header-actions {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    flex: none;
  }

  .theme-btn,
  .menu-btn {
    width: 2.5rem;
    height: 2.5rem;
  }

  @media (pointer: coarse) {
    .theme-btn,
    .menu-btn {
      width: 2.75rem;
      height: 2.75rem;
    }
  }

  .theme-btn :global(svg) {
    transition: transform 0.35s var(--ease);
  }

  .theme-btn:hover :global(svg) {
    transform: rotate(-18deg);
  }

  .menu-btn {
    display: none;
  }

  /* Panel menu seluler */
  .menu-backdrop {
    position: fixed;
    inset: 0;
    z-index: 64;
    background: rgba(8, 22, 18, 0.48);
    -webkit-backdrop-filter: blur(3px);
    backdrop-filter: blur(3px);
    animation: backdropIn 0.22s ease both;
    cursor: default;
  }

  .menu-panel {
    position: fixed;
    top: calc(var(--header-h) + 8px);
    left: 16px;
    right: 16px;
    z-index: 66;
    max-height: calc(100dvh - var(--header-h) - 28px);
    overflow-y: auto;
    padding: 1.25rem;
    border: 1px solid var(--line);
    border-radius: var(--radius-lg);
    background: var(--surface);
    box-shadow: var(--shadow-lg);
    animation: panelIn 0.28s var(--ease) both;
  }

  .menu-title {
    margin-bottom: 0.6rem;
    padding-inline: 0.35rem;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--ink-3);
  }

  .menu-list {
    list-style: none;
    display: grid;
    gap: 0.15rem;
  }

  .menu-list a {
    display: flex;
    align-items: center;
    gap: 0.85rem;
    padding: 0.82rem 0.4rem;
    border-radius: var(--radius-sm);
    color: var(--ink);
    transition: background-color 0.2s var(--ease);
  }

  .menu-list a:hover,
  .menu-list a:active {
    background: var(--brand-soft-2);
  }

  .menu-index {
    font-size: 0.7rem;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
    letter-spacing: 0.05em;
    color: var(--brand);
  }

  .menu-label {
    flex: 1;
    font-family: var(--font-serif);
    font-size: 1.22rem;
    font-weight: 500;
    line-height: 1.2;
  }

  .menu-list a :global(svg) {
    color: var(--ink-3);
    transition: transform 0.2s var(--ease), color 0.2s var(--ease);
  }

  .menu-list a:hover :global(svg) {
    color: var(--brand);
    transform: translateX(3px);
  }

  .menu-cta {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.6rem;
    margin-top: 1rem;
    padding-top: 1rem;
    border-top: 1px solid var(--line);
  }

  @keyframes backdropIn {
    from {
      opacity: 0;
    }
    to {
      opacity: 1;
    }
  }

  @keyframes panelIn {
    from {
      opacity: 0;
      transform: translateY(-10px) scale(0.985);
    }
    to {
      opacity: 1;
      transform: translateY(0) scale(1);
    }
  }

  @media (max-width: 980px) {
    .desktop-nav {
      display: none;
    }

    .menu-btn {
      display: inline-flex;
    }
  }

  @media (max-width: 560px) {
    .header-cta {
      display: none;
    }

    .brand-tag {
      display: none;
    }

    .brand-mark {
      width: 2.2rem;
      height: 2.2rem;
    }

    .brand-name {
      font-size: 1.16rem;
    }
  }

  @media (max-width: 380px) {
    .menu-cta {
      grid-template-columns: 1fr;
    }
  }
</style>
