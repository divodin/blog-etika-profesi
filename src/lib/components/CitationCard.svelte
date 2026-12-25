<script>
  import Icon from './Icon.svelte';
  import { copyText, articleUrl } from '../clipboard.js';
  import { showToast } from '../toast.svelte.js';

  let { citation = '', meta } = $props();

  let copied = $state(false);
  let timer;

  const mailto = $derived(
    `mailto:${meta.email}?subject=${encodeURIComponent(`Tanggapan atas artikel: ${meta.titleMain}`)}`,
  );

  async function copyCitation() {
    const url = articleUrl();
    const suffix = /^https?:/i.test(url) ? ` Diakses ${meta.dateLabel}, dari ${url}` : '';
    const ok = await copyText(`${citation}${suffix}`);
    if (ok) {
      copied = true;
      showToast('Sitasi artikel disalin');
      clearTimeout(timer);
      timer = setTimeout(() => (copied = false), 2200);
    } else {
      showToast('Gagal menyalin sitasi', 'error');
    }
  }
</script>

<section class="cite-card" aria-labelledby="sitasi-title">
  <span class="cite-icon" aria-hidden="true"><Icon name="quote" size={22} /></span>
  <div class="cite-body">
    <p class="eyebrow">Sitasi Artikel</p>
    <h2 id="sitasi-title">Gunakan dalam tulisan Anda</h2>
    <p class="cite-text">{citation}</p>
    <div class="cite-actions">
      <button class="btn btn--primary btn--sm" type="button" onclick={copyCitation}>
        <Icon name={copied ? 'check' : 'copy'} size={15} />
        {copied ? 'Sitasi tersalin' : 'Salin sitasi'}
      </button>
      <a class="btn btn--outline btn--sm" href={mailto}>
        <Icon name="mail" size={15} />
        Hubungi penulis
      </a>
    </div>
  </div>
</section>

<style>
  .cite-card {
    display: grid;
    grid-template-columns: auto minmax(0, 1fr);
    gap: 1.15rem;
    margin-top: clamp(2.6rem, 5vw, 3.6rem);
    padding: clamp(1.3rem, 3vw, 2rem);
    border: 1px solid var(--line);
    border-radius: var(--radius-lg);
    background: linear-gradient(135deg, var(--surface) 0%, var(--brand-soft-2) 100%);
    box-shadow: var(--shadow-sm);
  }

  .cite-icon {
    display: grid;
    place-items: center;
    width: 3rem;
    height: 3rem;
    border-radius: 14px;
    background: var(--brand-soft);
    color: var(--brand);
  }

  .cite-body h2 {
    margin-top: 0.35rem;
    font-family: var(--font-serif);
    font-size: clamp(1.35rem, 1.1rem + 0.8vw, 1.7rem);
    font-weight: 600;
    line-height: 1.15;
    letter-spacing: -0.012em;
    color: var(--ink);
  }

  .cite-text {
    margin-top: 0.7rem;
    font-family: var(--font-serif);
    font-size: 1.02rem;
    line-height: 1.7;
    color: var(--ink-2);
    overflow-wrap: anywhere;
  }

  .cite-actions {
    display: flex;
    flex-wrap: wrap;
    gap: 0.55rem;
    margin-top: 1.15rem;
  }

  @media (max-width: 560px) {
    .cite-card {
      grid-template-columns: minmax(0, 1fr);
      gap: 0.9rem;
    }

    .cite-actions .btn {
      flex: 1 1 auto;
    }
  }
</style>
