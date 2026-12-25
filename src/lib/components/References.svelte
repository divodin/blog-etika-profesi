<script>
  import Icon from './Icon.svelte';
  import { copyText } from '../clipboard.js';
  import { showToast } from '../toast.svelte.js';

  let { references = [] } = $props();

  let copied = $state(false);
  let timer;

  function linkify(html) {
    return html.replace(/(https?:\/\/[^\s<]+)/g, (raw) => {
      let url = raw;
      let trail = '';
      while (/[.,;:]$/.test(url)) {
        trail = url.slice(-1) + trail;
        url = url.slice(0, -1);
      }
      const safe = url.replace(/"/g, '&quot;');
      return `<a class="ref-link" href="${safe}" target="_blank" rel="noopener noreferrer">${url}</a>${trail}`;
    });
  }

  function toPlainText(html) {
    return html
      .replace(/<[^>]+>/g, '')
      .replace(/&amp;/g, '&')
      .replace(/&quot;/g, '"')
      .replace(/&#x27;/g, "'")
      .replace(/&lt;/g, '<')
      .replace(/&gt;/g, '>')
      .replace(/\s+/g, ' ')
      .trim();
  }

  async function copyAll() {
    const text = references.map((ref) => toPlainText(ref.html)).join('\n\n');
    const ok = await copyText(text);
    if (ok) {
      copied = true;
      showToast(`${references.length} entri daftar pustaka disalin`);
      clearTimeout(timer);
      timer = setTimeout(() => (copied = false), 2200);
    } else {
      showToast('Gagal menyalin daftar pustaka', 'error');
    }
  }
</script>

<section class="references" id="daftar-pustaka" data-toc-id="daftar-pustaka" aria-labelledby="pustaka-title">
  <header class="refs-head">
    <div>
      <p class="eyebrow">Rujukan</p>
      <h2 id="pustaka-title">
        Daftar Pustaka
        <span class="refs-count">{references.length} sumber</span>
      </h2>
    </div>
    <button class="btn btn--outline btn--sm" type="button" onclick={copyAll} aria-label="Salin semua entri daftar pustaka">
      <Icon name={copied ? 'check' : 'copy'} size={15} />
      {copied ? 'Tersalin' : 'Salin semua'}
    </button>
  </header>

  <ol class="ref-list" role="list">
    {#each references as ref, i (i)}
      <li>
        <span class="ref-text">{@html linkify(ref.html)}</span>
      </li>
    {/each}
  </ol>

  <p class="refs-note">
    <Icon name="info" size={15} />
    Seluruh rujukan dipertahankan dari artikel asli, diurutkan secara alfabetis, dan dilengkapi tautan DOI/URL bila
    tersedia.
  </p>
</section>

<style>
  .references {
    margin-top: clamp(3.2rem, 7vw, 4.6rem);
    padding-top: 2rem;
    border-top: 1px solid var(--line);
  }

  .refs-head {
    display: flex;
    flex-wrap: wrap;
    align-items: flex-end;
    justify-content: space-between;
    gap: 0.9rem 1.25rem;
    margin-bottom: 1.2rem;
  }

  .refs-head h2 {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem 0.7rem;
    margin-top: 0.4rem;
    font-family: var(--font-serif);
    font-size: clamp(1.9rem, 1.35rem + 1.8vw, 2.5rem);
    font-weight: 600;
    line-height: 1.08;
    letter-spacing: -0.018em;
    color: var(--ink);
  }

  .refs-count {
    padding: 0.32rem 0.62rem;
    border-radius: var(--radius-full);
    background: var(--brand-soft);
    color: var(--brand);
    font-family: var(--font-sans);
    font-size: 0.67rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    line-height: 1.3;
    text-transform: uppercase;
  }

  .ref-list {
    list-style: none;
    margin: 0;
    padding: 0;
  }

  .ref-list li {
    position: relative;
    padding: 1.02rem 0 1.02rem 2.1rem;
    border-bottom: 1px solid var(--line);
  }

  .ref-list li:first-child {
    border-top: 1px solid var(--line);
  }

  .ref-list li::before {
    content: '';
    position: absolute;
    left: 0.45rem;
    top: 1.62rem;
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--line-2);
    transition:
      background-color 0.2s var(--ease),
      transform 0.2s var(--ease);
  }

  .ref-list li:hover::before {
    background: var(--accent);
    transform: scale(1.3);
  }

  .ref-text {
    display: block;
    padding-left: 1.5rem;
    text-indent: -1.5rem;
    font-family: var(--font-sans);
    font-size: 0.86rem;
    font-weight: 400;
    line-height: 1.72;
    color: var(--ink-2);
    overflow-wrap: anywhere;
    transition: color 0.2s var(--ease);
  }

  .ref-list li:hover .ref-text {
    color: var(--ink);
  }

  .ref-text :global(em) {
    font-style: italic;
    color: var(--ink);
  }

  .ref-text :global(a.ref-link) {
    color: var(--brand);
    text-decoration: underline;
    text-decoration-thickness: 1px;
    text-underline-offset: 2px;
    overflow-wrap: anywhere;
    transition: color 0.2s var(--ease);
  }

  .ref-text :global(a.ref-link:hover) {
    color: var(--brand-deep);
    text-decoration-thickness: 2px;
  }

  .refs-note {
    display: flex;
    align-items: flex-start;
    gap: 0.45rem;
    margin-top: 1rem;
    font-size: 0.76rem;
    line-height: 1.6;
    color: var(--ink-3);
  }

  .refs-note :global(svg) {
    margin-top: 0.15rem;
    color: var(--brand);
  }

  @media (max-width: 560px) {
    .refs-head {
      align-items: flex-start;
    }

    .refs-head button {
      flex: 1 1 auto;
    }

    .ref-list li {
      padding-left: 1.55rem;
    }

    .ref-list li::before {
      left: 0.15rem;
    }

    .ref-text {
      font-size: 0.82rem;
      padding-left: 1.25rem;
      text-indent: -1.25rem;
    }
  }
</style>
