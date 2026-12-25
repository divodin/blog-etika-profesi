<script>
  import Icon from './Icon.svelte';
  import { site, footerNav } from '../site.js';

  let { meta } = $props();
</script>

<footer class="footer">
  <div class="container footer-grid">
    <div class="f-brand">
      <a class="f-logo" href="#top" aria-label="{site.name} — kembali ke atas">
        <span class="f-mark"><Icon name="shield" size={21} /></span>
        <span class="f-logo-text">
          <b>{site.name}</b>
          <i>{site.tagline}</i>
        </span>
      </a>
      <p class="f-desc">{site.description}</p>
      <a class="f-mail" href="mailto:{site.email}">
        <Icon name="mail" size={15} />
        {site.email}
      </a>
    </div>

    <nav class="f-col" aria-label="Navigasi footer">
      <p class="f-title">Jelajahi</p>
      <ul>
        {#each footerNav as item (item.href)}
          <li><a href={item.href}>{item.label}</a></li>
        {/each}
      </ul>
    </nav>

    <div class="f-col">
      <p class="f-title">Kembali ke bacaan</p>
      <p class="f-note">Lanjutkan membaca bagian tertentu atau kembali ke awal artikel.</p>
      <div class="f-actions">
        <a class="btn btn--sm footer-primary" href="#pendahuluan">
          <Icon name="book-open" size={15} />
          Mulai Membaca
        </a>
        <a class="btn btn--icon btn--sm footer-icon" href="#top" aria-label="Kembali ke atas" title="Kembali ke atas">
          <Icon name="arrow-up" size={17} />
        </a>
      </div>
    </div>
  </div>

  <div class="container footer-bottom">
    <p>© {meta.year} {site.name} · Prototipe blog statis yang dibangun dengan Svelte.</p>
    <p>Artikel: {meta.author} · {meta.monthLabel}</p>
  </div>
</footer>

<style>
  .footer {
    --f-bg: #082a23;
    --f-ink: #e6f1ec;
    --f-muted: #a3bcb4;
    --f-line: rgba(255, 255, 255, 0.12);
    --f-gold: #f0b867;
    position: relative;
    overflow: hidden;
    margin-top: clamp(3rem, 6vw, 4.5rem);
    background:
      radial-gradient(700px 380px at 92% 0%, rgba(31, 146, 118, 0.28) 0%, transparent 65%),
      radial-gradient(520px 320px at 0% 100%, rgba(194, 119, 28, 0.18) 0%, transparent 70%),
      var(--f-bg);
    color: var(--f-ink);
  }

  .footer :focus-visible {
    outline-color: var(--f-gold);
    box-shadow: none;
  }

  .footer-grid {
    display: grid;
    grid-template-columns: minmax(0, 1.35fr) minmax(0, 0.75fr) minmax(0, 0.9fr);
    gap: clamp(2rem, 5vw, 4rem);
    padding-block: clamp(2.75rem, 5vw, 4rem) 2.25rem;
  }

  .f-logo {
    display: inline-flex;
    align-items: center;
    gap: 0.7rem;
    border-radius: var(--radius-sm);
  }

  .f-mark {
    display: grid;
    place-items: center;
    width: 2.6rem;
    height: 2.6rem;
    border-radius: 14px;
    background: #f3e7cf;
    color: #0b2a23;
    transition: transform 0.25s var(--ease);
  }

  .f-logo:hover .f-mark {
    transform: rotate(-4deg) scale(1.04);
  }

  .f-logo-text {
    display: flex;
    flex-direction: column;
    line-height: 1;
  }

  .f-logo-text b {
    font-family: var(--font-serif);
    font-size: 1.42rem;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: #fffdf8;
  }

  .f-logo-text i {
    margin-top: 0.28rem;
    font-size: 0.62rem;
    font-style: normal;
    font-weight: 600;
    letter-spacing: 0.11em;
    text-transform: uppercase;
    color: var(--f-muted);
  }

  .f-desc {
    max-width: 42ch;
    margin-top: 1.05rem;
    font-size: 0.87rem;
    line-height: 1.75;
    color: var(--f-muted);
  }

  .f-mail {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    margin-top: 1.15rem;
    padding: 0.5rem 0.85rem;
    border: 1px solid var(--f-line);
    border-radius: var(--radius-full);
    background: rgba(255, 255, 255, 0.04);
    color: #f3e7cf;
    font-size: 0.78rem;
    font-weight: 500;
    transition: background-color 0.2s var(--ease), border-color 0.2s var(--ease);
  }

  .f-mail:hover {
    background: rgba(255, 255, 255, 0.1);
    border-color: rgba(255, 255, 255, 0.24);
  }

  .f-title {
    margin-bottom: 0.9rem;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--f-gold);
  }

  .f-col ul {
    list-style: none;
    display: grid;
    gap: 0.1rem;
  }

  .f-col li a {
    display: inline-block;
    padding-block: 0.32rem;
    font-size: 0.86rem;
    font-weight: 500;
    color: #c9dcd5;
    border-radius: 4px;
    transition: color 0.2s var(--ease), transform 0.2s var(--ease);
  }

  .f-col li a:hover {
    color: #fffdf8;
    transform: translateX(3px);
  }

  .f-note {
    max-width: 30ch;
    margin-bottom: 1.1rem;
    font-size: 0.84rem;
    line-height: 1.65;
    color: var(--f-muted);
  }

  .f-actions {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.55rem;
  }

  .footer-primary {
    background: #f3e7cf;
    color: #0b2a23;
  }

  .footer-primary:hover {
    background: #fffaf0;
  }

  .footer-icon {
    border: 1px solid var(--f-line);
    color: var(--f-ink);
  }

  .footer-icon:hover {
    background: rgba(255, 255, 255, 0.1);
    border-color: rgba(255, 255, 255, 0.24);
  }

  .footer-bottom {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.4rem 1.5rem;
    padding-block: 1.2rem 1.4rem;
    border-top: 1px solid var(--f-line);
    font-size: 0.75rem;
    line-height: 1.6;
    color: #8faaa1;
  }

  @media (max-width: 880px) {
    .footer-grid {
      grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
    }

    .f-brand {
      grid-column: 1 / -1;
    }
  }

  @media (max-width: 560px) {
    .footer-grid {
      grid-template-columns: minmax(0, 1fr);
      gap: 2rem;
    }

    .footer-bottom {
      flex-direction: column;
      align-items: flex-start;
    }
  }

  /* Ruang ekstra agar teks terakhir tidak tertutup tombol mengambang (Daftar Isi & Kembali ke atas). */
  @media (max-width: 1119px) {
    .footer-bottom {
      padding-bottom: 5.4rem;
    }
  }
</style>
