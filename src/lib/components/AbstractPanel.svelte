<script>
  import Icon from './Icon.svelte';

  let { abstract, meta } = $props();

  let active = $state('id');

  const langs = $derived([
    {
      key: 'id',
      code: 'ID',
      tab: abstract.labels.id.tab,
      keywordsLabel: abstract.labels.id.keywords,
      keywords: meta.keywords.id,
      text: abstract.id,
      words: abstract.idWords,
      htmlLang: 'id',
    },
    {
      key: 'en',
      code: 'EN',
      tab: abstract.labels.en.tab,
      keywordsLabel: abstract.labels.en.keywords,
      keywords: meta.keywords.en,
      text: abstract.en,
      words: abstract.enWords,
      htmlLang: 'en',
    },
  ]);

  const current = $derived(langs.find((item) => item.key === active) ?? langs[0]);

  function onTabKeydown(event) {
    if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
    event.preventDefault();
    const next =
      event.key === 'Home' ? 'id' : event.key === 'End' ? 'en' : active === 'id' ? 'en' : 'id';
    active = next;
    document.getElementById(`abstrak-tab-${next}`)?.focus();
  }
</script>

<section class="abstract" id="abstrak" data-toc-id="abstrak" aria-labelledby="abstrak-title">
  <div class="container abstract-grid">
    <div class="abstract-intro">
      <p class="eyebrow">Ringkasan</p>
      <h2 id="abstrak-title">Abstrak &amp;<br />Abstract</h2>
      <p class="abstract-lead">
        Inti artikel dalam dua bahasa. Pilih tab untuk membaca versi Indonesia atau Inggris, lengkap dengan kata
        kunci.
      </p>

      <div class="abstract-facts">
        <div class="fact">
          <span class="fact-number">{abstract.idWords}</span>
          <span class="fact-label">kata · versi Indonesia</span>
        </div>
        <div class="fact">
          <span class="fact-number">{abstract.enWords}</span>
          <span class="fact-label">kata · versi Inggris</span>
        </div>
      </div>

      <p class="abstract-lang">
        <Icon name="globe" size={16} />
        {langs.length} bahasa · {meta.keywords.id.length} kata kunci
      </p>
    </div>

    <div class="abstract-card">
      <!-- Tombol panah ditangani pada tablist; setiap tab memakai roving tabindex. -->
      <!-- svelte-ignore a11y_interactive_supports_focus -->
      <div class="tabs" role="tablist" aria-label="Pilih bahasa abstrak" onkeydown={onTabKeydown}>
        {#each langs as lang (lang.key)}
          <button
            class="tab {active === lang.key ? 'is-active' : ''}"
            id="abstrak-tab-{lang.key}"
            type="button"
            role="tab"
            aria-selected={active === lang.key}
            aria-controls="abstrak-panel-{lang.key}"
            tabindex={active === lang.key ? 0 : -1}
            onclick={() => (active = lang.key)}
          >
            {lang.tab}
            <span class="tab-code">{lang.code}</span>
          </button>
        {/each}
      </div>

      {#key active}
        <div
          class="pane"
          id="abstrak-panel-{current.key}"
          role="tabpanel"
          aria-labelledby="abstrak-tab-{current.key}"
          lang={current.htmlLang}
        >
          <p class="abstract-text">{@html current.text}</p>
          <div class="keywords">
            <span class="keywords-label">{current.keywordsLabel}</span>
            <ul class="chips" aria-label="{current.keywordsLabel} ({current.code})">
              {#each current.keywords as keyword (keyword)}
                <li>{keyword}</li>
              {/each}
            </ul>
          </div>
        </div>
      {/key}
    </div>
  </div>
</section>

<style>
  .abstract {
    position: relative;
    padding: clamp(3rem, 6vw, 4.8rem) 0;
    background: var(--bg-2);
    border-top: 1px solid var(--line);
    border-bottom: 1px solid var(--line);
  }

  .abstract-grid {
    display: grid;
    grid-template-columns: minmax(0, 0.78fr) minmax(0, 1.22fr);
    gap: clamp(1.8rem, 5vw, 4.2rem);
    align-items: start;
  }

  .abstract-intro h2 {
    margin-top: 0.55rem;
    font-family: var(--font-serif);
    font-size: clamp(2rem, 1.35rem + 2.2vw, 2.9rem);
    font-weight: 600;
    line-height: 1.02;
    letter-spacing: -0.022em;
    color: var(--ink);
  }

  .abstract-lead {
    max-width: 36ch;
    margin-top: 1.15rem;
    font-size: 0.93rem;
    line-height: 1.7;
    color: var(--ink-2);
  }

  .abstract-facts {
    display: flex;
    flex-wrap: wrap;
    gap: 1.25rem 1.75rem;
    margin-top: 1.75rem;
  }

  .fact {
    display: flex;
    flex-direction: column;
    gap: 0.12rem;
  }

  .fact-number {
    font-family: var(--font-serif);
    font-size: 2rem;
    font-weight: 600;
    line-height: 1;
    letter-spacing: -0.02em;
    color: var(--brand);
  }

  .fact-label {
    font-size: 0.74rem;
    font-weight: 500;
    color: var(--ink-3);
  }

  .abstract-lang {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    margin-top: 1.6rem;
    padding: 0.45rem 0.8rem;
    border-radius: var(--radius-full);
    border: 1px solid var(--line);
    background: var(--surface);
    font-size: 0.76rem;
    font-weight: 500;
    color: var(--ink-2);
  }

  .abstract-lang :global(svg) {
    color: var(--brand);
  }

  .abstract-card {
    min-width: 0;
    padding: clamp(1.25rem, 2.6vw, 2rem);
    border: 1px solid var(--line);
    border-radius: var(--radius-lg);
    background: var(--surface);
    box-shadow: var(--shadow-md);
  }

  .tabs {
    display: inline-flex;
    gap: 0.25rem;
    max-width: 100%;
    padding: 0.3rem;
    border: 1px solid var(--line);
    border-radius: var(--radius-full);
    background: var(--surface-2);
  }

  .tab {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    padding: 0.6rem 1.05rem;
    border-radius: var(--radius-full);
    font-size: 0.84rem;
    font-weight: 600;
    line-height: 1.1;
    color: var(--ink-2);
    white-space: nowrap;
    transition:
      background-color 0.2s var(--ease),
      color 0.2s var(--ease),
      box-shadow 0.2s var(--ease);
  }

  .tab:hover {
    color: var(--ink);
    background: color-mix(in srgb, var(--surface) 65%, transparent);
  }

  @media (pointer: coarse) {
    .tab {
      min-height: 2.75rem;
    }
  }

  .tab.is-active {
    background: var(--btn-bg);
    color: var(--btn-fg);
    box-shadow: 0 8px 16px -10px rgba(8, 63, 51, 0.7);
  }

  .tab.is-active:hover {
    background: var(--btn-bg);
    color: var(--btn-fg);
  }

  .tab-code {
    padding: 0.16rem 0.4rem;
    border-radius: var(--radius-full);
    background: color-mix(in srgb, currentColor 14%, transparent);
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.08em;
  }

  .pane {
    animation: paneIn 0.32s var(--ease) both;
  }

  .abstract-text {
    margin-top: 1.4rem;
    font-family: var(--font-serif);
    font-size: clamp(1.04rem, 0.4vw + 0.98rem, 1.14rem);
    line-height: 1.78;
    color: var(--ink-2);
    text-align: justify;
    hyphens: auto;
  }

  .abstract-text :global(em) {
    font-style: italic;
  }

  .keywords {
    margin-top: 1.5rem;
    padding-top: 1.15rem;
    border-top: 1px dashed var(--line-2);
  }

  .keywords-label {
    display: block;
    margin-bottom: 0.65rem;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--ink-3);
  }

  .chips {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
    list-style: none;
  }

  .chips li {
    padding: 0.38rem 0.78rem;
    border: 1px solid var(--line);
    border-radius: var(--radius-full);
    background: var(--brand-soft-2);
    font-size: 0.77rem;
    font-weight: 500;
    line-height: 1.3;
    color: var(--ink-2);
  }

  @keyframes paneIn {
    from {
      opacity: 0;
      transform: translateY(6px);
    }
    to {
      opacity: 1;
      transform: translateY(0);
    }
  }

  @media (max-width: 900px) {
    .abstract-grid {
      grid-template-columns: minmax(0, 1fr);
      gap: 1.75rem;
    }

    .abstract-intro h2 br {
      display: none;
    }

    .abstract-lead {
      max-width: 54ch;
    }

    .abstract-facts {
      margin-top: 1.3rem;
    }
  }

  @media (max-width: 520px) {
    .tabs {
      display: flex;
      width: 100%;
    }

    .tab {
      flex: 1;
      padding-inline: 0.7rem;
    }

    .abstract-text {
      text-align: left;
    }
  }
</style>
