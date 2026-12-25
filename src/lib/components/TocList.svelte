<script>
  let {
    items = [],
    activeId = '',
    onNavigate = () => {},
    ariaLabel = 'Daftar isi artikel',
  } = $props();

  // Tandai setiap item dengan bagian (level 1) induknya.
  const rows = $derived.by(() => {
    let root = '';
    return items.map((item) => {
      if (item.level === 1) root = item.id;
      return { ...item, root };
    });
  });

  const activeRoot = $derived(rows.find((row) => row.id === activeId)?.root ?? '');

  let navEl = $state(null);

  // Gulirkan daftar isi secara internal (tanpa menggeser halaman) agar butir aktif selalu terlihat.
  $effect(() => {
    if (!activeId || !navEl) return;

    const link = Array.from(navEl.querySelectorAll('a[href^="#"]')).find(
      (a) => a.getAttribute('href') === `#${activeId}`,
    );
    const scroller = link?.closest('.toc-scroll, .sheet-scroll');
    if (!link || !scroller) return;

    const linkRect = link.getBoundingClientRect();
    const boxRect = scroller.getBoundingClientRect();
    const pad = 14;
    let delta = 0;

    if (linkRect.top < boxRect.top + pad) delta = linkRect.top - boxRect.top - pad;
    else if (linkRect.bottom > boxRect.bottom - pad) delta = linkRect.bottom - boxRect.bottom + pad;
    if (!delta) return;

    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    scroller.scrollTo({ top: scroller.scrollTop + delta, behavior: reduce ? 'auto' : 'smooth' });
  });
</script>

<nav aria-label={ariaLabel} bind:this={navEl}>
  <ol class="toc" role="list">
    {#each rows as item (item.id)}
      <li
        class="toc-item level-{item.level} {activeId === item.id ? 'is-active' : ''} {item.level === 1 &&
        activeRoot === item.id
          ? 'in-section'
          : ''} {item.level > 1 && item.root === activeRoot ? 'in-active-section' : ''}"
      >
        <a
          href="#{item.id}"
          aria-current={activeId === item.id ? 'location' : undefined}
          onclick={() => onNavigate(item.id)}
        >
          <span class="num" aria-hidden="true">{item.number || '•'}</span>
          <span class="label">{item.title}</span>
        </a>
      </li>
    {/each}
  </ol>
</nav>

<style>
  .toc {
    display: flex;
    flex-direction: column;
    gap: 2px;
    list-style: none;
    margin: 0;
    padding: 0;
  }

  .toc-item {
    min-width: 0;
  }

  .level-1 {
    margin-top: 0.5rem;
  }

  .level-1:first-child {
    margin-top: 0;
  }

  .toc-item a {
    position: relative;
    display: flex;
    align-items: flex-start;
    gap: 0.5rem;
    padding: 0.42rem 0.65rem;
    border-radius: 10px;
    font-size: 0.82rem;
    font-weight: 500;
    line-height: 1.42;
    color: var(--ink-2);
    transition:
      background-color 0.18s var(--ease),
      color 0.18s var(--ease);
  }

  .level-1 a {
    padding-block: 0.5rem;
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--ink);
  }

  .level-2 a {
    padding-left: 1rem;
  }

  .level-3 a {
    padding-left: 1.45rem;
    font-size: 0.775rem;
    color: var(--ink-3);
  }

  .num {
    flex: none;
    min-width: 1.95rem;
    padding-top: 0.1rem;
    font-family: var(--font-sans);
    font-size: 0.67rem;
    font-weight: 700;
    letter-spacing: 0.02em;
    font-variant-numeric: tabular-nums;
    color: var(--ink-3);
  }

  .level-1 .num {
    min-width: 1.45rem;
    font-size: 0.7rem;
    letter-spacing: 0.05em;
    color: var(--brand);
  }

  .level-3 .num {
    min-width: 2.3rem;
  }

  .label {
    min-width: 0;
  }

  .level-2 .label,
  .level-3 .label {
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }

  .toc-item a:hover {
    background: var(--surface-2);
    color: var(--ink);
  }

  .level-1.in-section > a {
    color: var(--brand);
  }

  .toc-item.is-active > a {
    background: var(--brand-soft);
    color: var(--brand-deep);
    font-weight: 650;
  }

  .level-2.is-active > a,
  .level-3.is-active > a {
    background: var(--brand-soft-2);
    color: var(--ink);
    box-shadow: inset 2px 0 0 var(--brand);
  }

  .is-active > a .num {
    color: var(--brand);
  }

  .toc-item a:focus-visible {
    box-shadow: var(--focus);
    outline: none;
  }
</style>
