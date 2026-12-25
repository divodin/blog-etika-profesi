<script>
  import TocList from './TocList.svelte';

  let {
    items = [],
    activeId = '',
    progress = 0,
    onNavigate = () => {},
  } = $props();
</script>

<div class="toc-panel">
  <div class="toc-head">
    <div>
      <p class="eyebrow">Navigasi</p>
      <h2 class="toc-title">Daftar Isi</h2>
    </div>
    <span class="toc-percent" aria-label="{progress}% artikel dibaca">{progress}%</span>
  </div>

  <div class="toc-bar" aria-hidden="true">
    <span style:width="{progress}%"></span>
  </div>

  <div class="toc-scroll">
    <TocList {items} {activeId} {onNavigate} ariaLabel="Daftar isi artikel (sidebar)" />
  </div>
</div>

<style>
  .toc-panel {
    display: flex;
    flex-direction: column;
    min-height: 0;
  }

  .toc-head {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 0.75rem;
    padding-inline: 0.2rem;
  }

  .toc-title {
    margin-top: 0.3rem;
    font-family: var(--font-serif);
    font-size: 1.35rem;
    font-weight: 600;
    line-height: 1.1;
    letter-spacing: -0.012em;
    color: var(--ink);
  }

  .toc-percent {
    flex: none;
    padding: 0.3rem 0.58rem;
    border-radius: var(--radius-full);
    background: var(--brand-soft);
    color: var(--brand);
    font-size: 0.71rem;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
    line-height: 1.3;
  }

  .toc-bar {
    height: 3px;
    margin: 0.85rem 0.2rem 0.9rem;
    overflow: hidden;
    border-radius: var(--radius-full);
    background: var(--line);
  }

  .toc-bar span {
    display: block;
    height: 100%;
    border-radius: inherit;
    background: linear-gradient(90deg, var(--brand), var(--accent));
    transition: width 0.2s linear;
  }

  .toc-scroll {
    min-height: 0;
    max-height: calc(100vh - var(--header-h) - 215px);
    overflow-y: auto;
    overscroll-behavior: contain;
    padding-right: 6px;
    margin-right: -6px;
    scrollbar-width: thin;
    scrollbar-color: var(--line-2) transparent;
  }

  .toc-scroll::-webkit-scrollbar {
    width: 6px;
  }

  .toc-scroll::-webkit-scrollbar-thumb {
    border-radius: 999px;
    background: var(--line-2);
  }

  .toc-scroll::-webkit-scrollbar-track {
    background: transparent;
  }
</style>
