<script>
  import Icon from './Icon.svelte';

  let { stats = [] } = $props();
</script>

<section class="stats" aria-labelledby="stats-title">
  <div class="container">
    <div class="stats-card">
      <div class="stats-head">
        <div>
          <p class="eyebrow">Angka Kunci</p>
          <h2 id="stats-title">Skala persoalan dalam angka</h2>
        </div>
        <p class="stats-source">
          <Icon name="info" size={15} />
          Sumber: PPATK dalam Oktavianiasih (2025)
        </p>
      </div>

      <div class="stats-grid">
        {#each stats as stat, i (stat.label)}
          <article class="stat">
            <div class="stat-top">
              <span class="stat-index">0{i + 1}</span>
              <span class="stat-icon"><Icon name={stat.icon} size={19} /></span>
            </div>
            <p class="stat-value">
              {stat.value}<span class="stat-unit">{stat.unit}</span>
            </p>
            <p class="stat-label">{stat.label}</p>
            <p class="stat-note">{stat.note}</p>
          </article>
        {/each}
      </div>
    </div>
  </div>
</section>

<style>
  .stats {
    position: relative;
    z-index: 3;
    margin-top: -1.5rem;
    padding-bottom: clamp(2.4rem, 4vw, 3.4rem);
  }

  .stats-card {
    padding: clamp(1.35rem, 2.8vw, 2rem) clamp(1.2rem, 3vw, 2.2rem);
    border: 1px solid var(--line);
    border-radius: var(--radius-lg);
    background: var(--surface);
    box-shadow: var(--shadow-md);
  }

  .stats-head {
    display: flex;
    flex-wrap: wrap;
    align-items: flex-end;
    justify-content: space-between;
    gap: 0.6rem 1.5rem;
    padding-bottom: 1.15rem;
    border-bottom: 1px solid var(--line);
  }

  .stats-head h2 {
    margin-top: 0.35rem;
    font-family: var(--font-serif);
    font-size: clamp(1.35rem, 1.1rem + 0.8vw, 1.7rem);
    font-weight: 600;
    line-height: 1.15;
    letter-spacing: -0.012em;
    color: var(--ink);
  }

  .stats-source {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.75rem;
    font-weight: 500;
    color: var(--ink-3);
  }

  .stats-source :global(svg) {
    color: var(--accent);
  }

  .stats-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }

  .stat {
    position: relative;
    padding: 1.25rem clamp(0.9rem, 2vw, 1.6rem) 0.25rem;
  }

  .stat:first-child {
    padding-left: 0;
  }

  .stat:last-child {
    padding-right: 0;
  }

  .stat + .stat {
    border-left: 1px solid var(--line);
  }

  .stat-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    margin-bottom: 0.85rem;
  }

  .stat-index {
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    font-variant-numeric: tabular-nums;
    color: var(--ink-3);
  }

  .stat-icon {
    display: grid;
    place-items: center;
    width: 2.35rem;
    height: 2.35rem;
    border-radius: 12px;
    background: var(--brand-soft);
    color: var(--brand);
  }

  .stat-value {
    display: flex;
    flex-wrap: wrap;
    align-items: baseline;
    gap: 0.35rem;
    font-family: var(--font-serif);
    font-size: clamp(2.2rem, 1.4rem + 2.3vw, 3rem);
    font-weight: 600;
    line-height: 1;
    letter-spacing: -0.025em;
    color: var(--brand);
  }

  .stat-unit {
    font-family: var(--font-sans);
    font-size: 0.9rem;
    font-weight: 700;
    letter-spacing: 0;
    color: var(--ink);
  }

  .stat-label {
    margin-top: 0.6rem;
    font-size: 0.9rem;
    font-weight: 500;
    line-height: 1.5;
    color: var(--ink);
    text-wrap: pretty;
  }

  .stat-note {
    margin-top: 0.35rem;
    font-size: 0.76rem;
    line-height: 1.45;
    color: var(--ink-3);
  }

  @media (max-width: 860px) {
    .stats-grid {
      grid-template-columns: minmax(0, 1fr);
    }

    .stat {
      display: grid;
      grid-template-columns: auto minmax(0, 1fr);
      column-gap: 1rem;
      padding: 1.15rem 0;
    }

    .stat:first-child {
      padding-top: 1.2rem;
    }

    .stat:last-child {
      padding-bottom: 0;
    }

    .stat + .stat {
      border-left: 0;
      border-top: 1px solid var(--line);
    }

    .stat-top {
      grid-row: span 3;
      flex-direction: column;
      align-items: flex-start;
      justify-content: flex-start;
      margin-bottom: 0;
    }

    .stat-value {
      font-size: clamp(2rem, 8vw, 2.6rem);
    }

    .stat-label {
      margin-top: 0.45rem;
    }
  }

  @media (max-width: 500px) {
    .stats {
      margin-top: -1rem;
    }

    .stat {
      grid-template-columns: minmax(0, 1fr);
    }

    .stat-top {
      flex-direction: row;
      align-items: center;
      justify-content: space-between;
      grid-row: auto;
      margin-bottom: 0.7rem;
    }
  }
</style>
