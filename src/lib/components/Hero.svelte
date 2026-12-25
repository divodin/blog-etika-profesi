<script>
  import Icon from './Icon.svelte';
  import { copyText, shareArticle, articleUrl } from '../clipboard.js';
  import { showToast } from '../toast.svelte.js';

  let { meta } = $props();

  let copied = $state(false);
  let copyTimer;

  function initials(name) {
    return name
      .split(/\s+/)
      .filter(Boolean)
      .slice(0, 2)
      .map((part) => part[0])
      .join('')
      .toUpperCase();
  }

  async function handleCopy() {
    const ok = await copyText(articleUrl());
    if (ok) {
      copied = true;
      showToast('Tautan artikel disalin ke papan klip');
      clearTimeout(copyTimer);
      copyTimer = setTimeout(() => (copied = false), 2200);
    } else {
      showToast('Gagal menyalin tautan. Salin manual dari bilah alamat.', 'error');
    }
  }

  async function handleShare() {
    const result = await shareArticle({
      title: meta.title,
      text: meta.titleTail,
      url: articleUrl(),
    });
    if (result === 'copied') showToast('Tautan disalin — siap dibagikan');
    else if (result === 'failed') showToast('Gagal membagikan artikel', 'error');
  }
</script>

<section class="hero" id="top" aria-labelledby="judul-artikel">
  <div class="container hero-grid">
    <div class="hero-copy">
      <div class="hero-eyebrow">
        <span class="pill"><span class="pill-dot" aria-hidden="true"></span>Kajian Etika Profesi TI</span>
        <span class="hero-eyebrow-text">Artikel Jurnal · Vol. 01</span>
      </div>

      <h1 class="hero-title" id="judul-artikel">
        Tanggung Jawab Etis Profesional TI dan Platform Digital dalam Menekan <span class="mark">Konten Ilegal</span>
      </h1>
      <p class="hero-tail">{meta.titleTail}</p>
      <p class="hero-en" lang="en">{meta.titleEn}</p>

      <div class="byline">
        <span class="avatar" aria-hidden="true">{initials(meta.author)}</span>
        <div class="byline-text">
          <p class="byline-name">{meta.author}</p>
          <p class="byline-affil">{meta.affiliation}</p>
          <a class="byline-mail" href="mailto:{meta.email}">
            <Icon name="mail" size={13} />
            {meta.email}
          </a>
        </div>
      </div>

      <div class="hero-meta">
        <span><Icon name="calendar" size={15} />{meta.dateLabel}</span>
        <span><Icon name="clock" size={15} />±{meta.readingMinutes} menit baca</span>
        <span><Icon name="file-text" size={15} />{meta.refCount} referensi</span>
      </div>

      <div class="hero-actions">
        <a class="btn btn--primary btn--lg hero-btn-main" href="#pendahuluan">
          <Icon name="book-open" size={18} />
          Mulai Membaca
          <Icon name="arrow-down" size={17} />
        </a>
        <a class="btn btn--outline btn--lg hero-btn-second" href="#daftar-pustaka">
          <Icon name="file-text" size={17} />
          Daftar Pustaka
        </a>
        <span class="actions-sep" aria-hidden="true"></span>
        <button
          class="btn btn--icon btn--outline"
          type="button"
          onclick={handleCopy}
          aria-label={copied ? 'Tautan tersalin' : 'Salin tautan artikel'}
          title={copied ? 'Tersalin!' : 'Salin tautan'}
        >
          <Icon name={copied ? 'check' : 'link'} size={18} />
        </button>
        <button class="btn btn--icon btn--outline" type="button" onclick={handleShare} aria-label="Bagikan artikel" title="Bagikan">
          <Icon name="share" size={18} />
        </button>
      </div>
    </div>

    <div class="hero-art" aria-hidden="true">
      <div class="art-stage">
        <div class="mod-card">
          <div class="mod-head">
            <span class="mod-logo"><Icon name="shield" size={16} /></span>
            <span class="mod-titles">
              <b>Moderasi Konten</b>
              <span>Antrean tinjauan · Siaran langsung</span>
            </span>
            <span class="mod-live"><i></i>Aktif</span>
          </div>

          <div class="mod-tabs">
            <span class="is-on">Ditandai <b>2</b></span>
            <span>Menunggu <b>3</b></span>
            <span>Bersih</span>
          </div>

          <div class="mod-list">
            <div class="mod-row">
              <span class="mod-thumb tone-warn"><Icon name="file-text" size={14} /></span>
              <span class="mod-lines"><i></i><i></i></span>
              <span class="mod-tag tag-warn">Ditinjau</span>
            </div>
            <div class="mod-row">
              <span class="mod-thumb tone-danger"><Icon name="play" size={14} /></span>
              <span class="mod-lines"><i></i><i></i></span>
              <span class="mod-tag tag-danger">Dibatasi</span>
            </div>
            <div class="mod-row">
              <span class="mod-thumb tone-ok"><Icon name="file-text" size={14} /></span>
              <span class="mod-lines"><i></i><i></i></span>
              <span class="mod-tag tag-ok">Lolos</span>
            </div>
            <div class="mod-row">
              <span class="mod-thumb tone-warn"><Icon name="flag" size={14} /></span>
              <span class="mod-lines"><i></i><i></i></span>
              <span class="mod-tag tag-warn">Ditinjau</span>
            </div>
          </div>

          <div class="mod-foot">
            <Icon name="scale" size={13} />
            <span>UU ITE · Pasal 27 ayat (2) jo. Pasal 45 ayat (3)</span>
          </div>
        </div>

        <div class="float-card float-a">
          <span class="float-value">3,2 <small>juta</small></span>
          <span class="float-label">warga terlibat judi online</span>
        </div>

        <div class="float-card float-b">
          <span class="ring">
            <svg viewBox="0 0 44 44" width="40" height="40">
              <circle cx="22" cy="22" r="17" fill="none" stroke="#e8e0d1" stroke-width="5" />
              <circle
                cx="22"
                cy="22"
                r="17"
                fill="none"
                stroke="#0d5b4a"
                stroke-width="5"
                stroke-linecap="round"
                stroke-dasharray="85.5 106.8"
                transform="rotate(-90 22 22)"
              />
            </svg>
            <b>~80%</b>
          </span>
          <span class="float-label">habiskan hingga <b>Rp100.000</b> per hari</span>
        </div>

        <div class="float-chip">
          <Icon name="check-circle" size={14} />
          5.000 rekening diblokir
        </div>

        <div class="art-orb"></div>
      </div>
    </div>
  </div>
</section>

<style>
  .hero {
    position: relative;
    isolation: isolate;
    overflow: hidden;
    padding: calc(var(--header-h) + clamp(2.2rem, 5vw, 4.4rem)) 0 clamp(2.4rem, 5vw, 4rem);
    background: var(--bg);
  }

  .hero::before {
    content: '';
    position: absolute;
    inset: 0;
    z-index: -2;
    background:
      radial-gradient(760px 480px at 88% 4%, rgba(13, 91, 74, 0.14) 0%, transparent 66%),
      radial-gradient(640px 440px at 2% 96%, rgba(194, 119, 28, 0.12) 0%, transparent 70%),
      var(--bg);
  }

  .hero::after {
    content: '';
    position: absolute;
    inset: 0;
    z-index: -1;
    background-image: radial-gradient(rgba(19, 34, 29, 0.13) 1px, transparent 1px);
    background-size: 22px 22px;
    opacity: 0.55;
    -webkit-mask-image: linear-gradient(to bottom, #000 0%, transparent 72%);
    mask-image: linear-gradient(to bottom, #000 0%, transparent 72%);
    pointer-events: none;
  }

  :global([data-theme='dark']) .hero::after {
    background-image: radial-gradient(rgba(238, 244, 240, 0.1) 1px, transparent 1px);
  }

  .hero-grid {
    display: grid;
    grid-template-columns: minmax(0, 1.08fr) minmax(0, 0.92fr);
    gap: clamp(2rem, 5vw, 4.5rem);
    align-items: center;
  }

  .hero-copy {
    min-width: 0;
  }

  .hero-eyebrow {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.6rem 0.85rem;
    margin-bottom: 1.3rem;
  }

  .pill {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.42rem 0.85rem;
    border-radius: var(--radius-full);
    background: var(--brand-soft);
    color: var(--brand);
    font-size: 0.76rem;
    font-weight: 600;
    letter-spacing: 0.01em;
    line-height: 1.2;
  }

  .pill-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent);
    box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent) 22%, transparent);
  }

  .hero-eyebrow-text {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--ink-3);
  }

  .hero-title {
    font-family: var(--font-serif);
    font-size: clamp(2.35rem, 1.25rem + 3.7vw, 4.05rem);
    font-weight: 600;
    line-height: 1.03;
    letter-spacing: -0.028em;
    color: var(--ink);
    text-wrap: balance;
  }

  .mark {
    padding-inline: 0.05em;
    background: linear-gradient(180deg, transparent 63%, var(--accent-soft) 63%, var(--accent-soft) 93%, transparent 93%);
    -webkit-box-decoration-break: clone;
    box-decoration-break: clone;
  }

  .hero-tail {
    margin-top: 1.15rem;
    font-family: var(--font-serif);
    font-style: italic;
    font-size: clamp(1.18rem, 0.95rem + 0.75vw, 1.46rem);
    line-height: 1.36;
    color: var(--ink-2);
    text-wrap: pretty;
  }

  .hero-en {
    max-width: 48ch;
    margin-top: 0.95rem;
    padding-left: 0.9rem;
    border-left: 2px solid var(--line-2);
    font-size: 0.79rem;
    line-height: 1.6;
    color: var(--ink-3);
  }

  .byline {
    display: flex;
    align-items: center;
    gap: 0.85rem;
    margin-top: 1.75rem;
  }

  .avatar {
    display: grid;
    place-items: center;
    flex: none;
    width: 3rem;
    height: 3rem;
    border-radius: 50%;
    background: linear-gradient(140deg, var(--brand) 0%, var(--brand-deep) 100%);
    color: #fffdf8;
    font-family: var(--font-serif);
    font-size: 1.02rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    box-shadow: 0 10px 20px -12px rgba(8, 63, 51, 0.7);
  }

  .byline-text {
    min-width: 0;
  }

  .byline-name {
    font-size: 0.96rem;
    font-weight: 700;
    line-height: 1.3;
    color: var(--ink);
  }

  .byline-affil {
    margin-top: 0.12rem;
    font-size: 0.8rem;
    line-height: 1.45;
    color: var(--ink-3);
  }

  .byline-mail {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    margin-top: 0.3rem;
    font-size: 0.78rem;
    font-weight: 500;
    color: var(--brand);
    border-radius: 4px;
    word-break: break-word;
  }

  .byline-mail:hover {
    text-decoration: underline;
    text-underline-offset: 3px;
  }

  .hero-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem 1.1rem;
    margin-top: 1.2rem;
    font-size: 0.8rem;
    font-weight: 500;
    color: var(--ink-3);
  }

  .hero-meta span {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
  }

  .hero-meta :global(svg) {
    color: var(--brand);
  }

  .hero-actions {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.65rem;
    margin-top: 1.9rem;
  }

  .actions-sep {
    width: 1px;
    height: 1.9rem;
    margin-inline: 0.2rem;
    background: var(--line-2);
  }

  /* ---------- Ilustrasi hero (dekoratif) ---------- */
  .hero-art {
    min-width: 0;
    container-type: inline-size;
  }

  .art-stage {
    position: relative;
    width: 100%;
    max-width: 500px;
    aspect-ratio: 1 / 1.07;
    margin-inline: auto;
    overflow: hidden;
    border-radius: clamp(22px, 6cqw, 34px);
    background:
      radial-gradient(110% 90% at 18% 0%, #1c6d5a 0%, rgba(28, 109, 90, 0) 56%),
      linear-gradient(152deg, #0b3d33 0%, #0f5a4a 52%, #092f27 100%);
    box-shadow:
      0 34px 64px -28px rgba(7, 38, 31, 0.55),
      0 12px 26px -14px rgba(7, 38, 31, 0.35),
      inset 0 1px 0 rgba(255, 255, 255, 0.14);
    font-size: 15px;
    font-size: clamp(11px, 3.35cqw, 16px);
    color: #13221d;
  }

  .art-stage::before {
    content: '';
    position: absolute;
    inset: 0;
    background: repeating-radial-gradient(circle at 84% 8%, transparent 0 2.2em, rgba(255, 255, 255, 0.075) 2.2em 2.26em);
  }

  .art-stage::after {
    content: '';
    position: absolute;
    left: 0;
    bottom: 0;
    width: 52%;
    height: 44%;
    background-image: radial-gradient(rgba(255, 255, 255, 0.24) 1px, transparent 1.2px);
    background-size: 1.15em 1.15em;
    -webkit-mask-image: linear-gradient(40deg, #000 10%, transparent 78%);
    mask-image: linear-gradient(40deg, #000 10%, transparent 78%);
  }

  .art-orb {
    position: absolute;
    left: -3.2em;
    bottom: -3.2em;
    width: 12em;
    height: 12em;
    border-radius: 50%;
    background: radial-gradient(circle at 35% 30%, #efb45c 0%, #c2771c 55%, #8a4f0c 100%);
    opacity: 0.92;
    filter: blur(0.4px);
    box-shadow: 0 20px 50px -10px rgba(0, 0, 0, 0.45);
  }

  .mod-card {
    position: absolute;
    top: 16%;
    left: 6%;
    z-index: 2;
    width: 68%;
    padding: 1.05em;
    border-radius: 1.35em;
    background: #fffdf8;
    box-shadow:
      0 26px 48px -20px rgba(0, 0, 0, 0.55),
      0 2px 0 rgba(255, 255, 255, 0.7) inset;
    transform: rotate(-2.2deg);
    animation: cardIn 0.9s var(--ease) both;
  }

  .mod-head {
    display: flex;
    align-items: center;
    gap: 0.6em;
  }

  .mod-logo {
    display: grid;
    place-items: center;
    flex: none;
    width: 2.15em;
    height: 2.15em;
    border-radius: 0.72em;
    background: #0d5b4a;
    color: #fffdf8;
  }

  .mod-titles {
    display: flex;
    flex-direction: column;
    gap: 0.12em;
    min-width: 0;
    flex: 1;
  }

  .mod-titles b {
    font-size: 0.84em;
    font-weight: 700;
    line-height: 1.2;
    color: #13221d;
    white-space: nowrap;
  }

  .mod-titles span {
    font-size: 0.62em;
    font-weight: 500;
    line-height: 1.3;
    color: #6b756f;
    white-space: nowrap;
  }

  .mod-live {
    display: inline-flex;
    align-items: center;
    gap: 0.35em;
    flex: none;
    padding: 0.28em 0.55em;
    border-radius: 999px;
    background: #dcebe5;
    color: #0b5747;
    font-size: 0.6em;
    font-weight: 700;
    letter-spacing: 0.02em;
  }

  .mod-live i {
    width: 0.5em;
    height: 0.5em;
    border-radius: 50%;
    background: #1f9276;
    animation: pulse 1.8s ease-in-out infinite;
  }

  .mod-tabs {
    display: flex;
    gap: 0.35em;
    margin-top: 0.95em;
    padding-bottom: 0.7em;
    border-bottom: 1px solid #ece5d8;
    font-size: 0.64em;
    font-weight: 600;
    color: #77817c;
  }

  .mod-tabs span {
    padding: 0.32em 0.62em;
    border-radius: 999px;
    white-space: nowrap;
  }

  .mod-tabs .is-on {
    background: #13221d;
    color: #fffdf8;
  }

  .mod-tabs b {
    font-weight: 700;
    opacity: 0.85;
  }

  .mod-list {
    display: grid;
    gap: 0.48em;
    margin-top: 0.7em;
  }

  .mod-row {
    display: flex;
    align-items: center;
    gap: 0.55em;
    padding: 0.42em 0.5em;
    border-radius: 0.7em;
    background: #f7f3ea;
  }

  .mod-thumb {
    display: grid;
    place-items: center;
    flex: none;
    width: 1.85em;
    height: 1.85em;
    border-radius: 0.5em;
  }

  .mod-thumb :global(svg) {
    width: 1em;
    height: 1em;
  }

  .tone-warn {
    background: #f6e5c9;
    color: #9a5a0e;
  }

  .tone-danger {
    background: #f7ded8;
    color: #a63d2d;
  }

  .tone-ok {
    background: #dcebe5;
    color: #0d5b4a;
  }

  .mod-lines {
    display: flex;
    flex-direction: column;
    gap: 0.28em;
    flex: 1;
    min-width: 0;
  }

  .mod-lines i {
    display: block;
    height: 0.34em;
    border-radius: 999px;
    background: #e0d8c9;
  }

  .mod-lines i:first-child {
    width: 82%;
  }

  .mod-lines i:last-child {
    width: 54%;
  }

  .mod-tag {
    flex: none;
    padding: 0.22em 0.5em;
    border-radius: 999px;
    font-size: 0.56em;
    font-weight: 700;
    letter-spacing: 0.02em;
    white-space: nowrap;
  }

  .tag-warn {
    background: #f6e5c9;
    color: #8a4f0c;
  }

  .tag-danger {
    background: #f7ded8;
    color: #9c3527;
  }

  .tag-ok {
    background: #dcebe5;
    color: #0b5747;
  }

  .mod-foot {
    display: flex;
    align-items: center;
    gap: 0.4em;
    margin-top: 0.75em;
    font-size: 0.58em;
    font-weight: 600;
    line-height: 1.35;
    color: #6b756f;
  }

  .mod-foot :global(svg) {
    flex: none;
    color: #0d5b4a;
  }

  .float-card {
    position: absolute;
    z-index: 3;
    display: flex;
    flex-direction: column;
    gap: 0.15em;
    padding: 0.7em 0.85em;
    border-radius: 1em;
    background: #fffdf8;
    box-shadow: 0 20px 36px -18px rgba(0, 0, 0, 0.55);
  }

  .float-a {
    top: 5%;
    right: 3%;
    width: 45%;
    transform: rotate(2.2deg);
    animation: bobA 7s ease-in-out infinite alternate;
  }

  .float-b {
    right: 3%;
    bottom: 11%;
    flex-direction: row;
    align-items: center;
    gap: 0.6em;
    width: 50%;
    transform: rotate(1.6deg);
    animation: bobB 8s -2s ease-in-out infinite alternate;
  }

  .float-value {
    font-family: var(--font-serif);
    font-size: 1.55em;
    font-weight: 600;
    line-height: 1;
    letter-spacing: -0.02em;
    color: #0b5747;
  }

  .float-value small {
    font-size: 0.62em;
    font-weight: 500;
    letter-spacing: 0;
    color: #33443e;
  }

  .float-label {
    font-size: 0.64em;
    font-weight: 500;
    line-height: 1.35;
    color: #4b5a54;
  }

  .float-label b {
    font-weight: 700;
    color: #13221d;
  }

  .ring {
    display: inline-flex;
    align-items: center;
    gap: 0.35em;
    flex: none;
  }

  .ring b {
    font-family: var(--font-serif);
    font-size: 0.95em;
    font-weight: 600;
    color: #13221d;
  }

  .float-chip {
    position: absolute;
    left: 6%;
    bottom: 5.5%;
    z-index: 3;
    display: inline-flex;
    align-items: center;
    gap: 0.4em;
    padding: 0.5em 0.78em;
    border-radius: 999px;
    background: #fffdf8;
    color: #0b5747;
    font-size: 0.66em;
    font-weight: 700;
    white-space: nowrap;
    box-shadow: 0 16px 30px -16px rgba(0, 0, 0, 0.55);
    animation: bobC 6.5s -1s ease-in-out infinite alternate;
  }

  @keyframes cardIn {
    from {
      opacity: 0;
      transform: translateY(18px) rotate(-5deg) scale(0.96);
    }
    to {
      opacity: 1;
      transform: translateY(0) rotate(-2.2deg) scale(1);
    }
  }

  @keyframes bobA {
    from {
      transform: translateY(-5px) rotate(2.2deg);
    }
    to {
      transform: translateY(7px) rotate(1deg);
    }
  }

  @keyframes bobB {
    from {
      transform: translateY(6px) rotate(1.6deg);
    }
    to {
      transform: translateY(-6px) rotate(2.4deg);
    }
  }

  @keyframes bobC {
    from {
      transform: translateY(-3px) rotate(-1deg);
    }
    to {
      transform: translateY(4px) rotate(0.6deg);
    }
  }

  @keyframes pulse {
    0%,
    100% {
      opacity: 1;
      transform: scale(1);
    }
    50% {
      opacity: 0.45;
      transform: scale(0.8);
    }
  }

  @media (max-width: 980px) {
    .hero-grid {
      grid-template-columns: minmax(0, 1fr);
      gap: 2.75rem;
    }

    .hero-art {
      max-width: 520px;
      width: 100%;
      margin-inline: auto;
    }
  }

  @media (max-width: 560px) {
    .hero-actions {
      gap: 0.55rem;
    }

    /* Baris 1: CTA utama penuh. Baris 2: Daftar Pustaka + dua tombol ikon. */
    .hero-btn-main {
      flex: 1 1 100%;
    }

    .hero-btn-second {
      flex: 1 1 auto;
    }

    .actions-sep {
      display: none;
    }
  }

  @media (max-width: 400px) {
    .float-b {
      flex-direction: column;
      align-items: flex-start;
      gap: 0.4em;
    }
  }
</style>
