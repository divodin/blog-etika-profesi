<script>
  import Icon from './Icon.svelte';

  let { blocks = [] } = $props();

  function captionLabel(caption = '') {
    const match = caption.match(/^(Tabel\s+\d+\.)\s*/);
    return match ? match[1] : '';
  }

  function captionTitle(caption = '') {
    return caption.replace(/^Tabel\s+\d+\.\s*/, '');
  }
</script>

<div class="article-blocks">
  {#each blocks as block, i (i)}
    {#if block.type === 'h1'}
      <h2 class="sec-title" id={block.id} data-toc-id={block.id}>
        <span class="sec-kicker">Bagian {block.number}</span>
        <span class="sec-text">{@html block.html}</span>
      </h2>
    {:else if block.type === 'h2'}
      <h3 class="sub-title" id={block.id} data-toc-id={block.id}>
        <span class="sub-num">{block.number}</span>
        <span class="sub-text">{@html block.html}</span>
      </h3>
    {:else if block.type === 'h3'}
      <h4 class="subsub-title" id={block.id} data-toc-id={block.id}>
        <span class="subsub-num">{block.number}</span>
        <span>{@html block.html}</span>
      </h4>
    {:else if block.type === 'p'}
      <p class="prose {block.dropcap ? 'prose--dropcap' : ''}">{@html block.html}</p>
    {:else if block.type === 'ol'}
      <ol class="prose-list" role="list">
        {#each block.items as item, n}
          <li>
            <span class="li-num" aria-hidden="true">{n + 1}</span>
            <span class="li-text">{@html item}</span>
          </li>
        {/each}
      </ol>
    {:else if block.type === 'table'}
      <figure class="table-figure" id={block.id}>
        <figcaption class="table-caption">
          {#if captionLabel(block.caption)}<b>{captionLabel(block.caption)}</b>{/if}
          <span>{captionTitle(block.caption)}</span>
        </figcaption>

        <!-- Wilayah gulir harus dapat difokuskan agar bisa digeser dengan papan ketik (WCAG 2.1.1). -->
        <!-- svelte-ignore a11y_no_noninteractive_tabindex -->
        <div
          class="table-scroll"
          tabindex="0"
          role="region"
          aria-label="{block.caption} — geser ke samping untuk melihat seluruh kolom"
        >
          <table>
            <thead>
              <tr>
                {#each block.head as heading, h (h)}
                  <th scope="col">{heading}</th>
                {/each}
              </tr>
            </thead>
            <tbody>
              {#each block.rows as row, r (r)}
                <tr>
                  {#each row as cell, c (c)}
                    <td>{cell}</td>
                  {/each}
                </tr>
              {/each}
            </tbody>
          </table>
        </div>

        <p class="table-hint">
          <Icon name="arrow-right" size={14} />
          Geser tabel ke samping untuk melihat seluruh kolom.
        </p>
      </figure>
    {/if}
  {/each}
</div>

<style>
  .article-blocks {
    min-width: 0;
  }

  .article-blocks > .sec-title:first-child {
    margin-top: 0;
    padding-top: 0;
    border-top: 0;
  }

  .table-figure {
    margin: 2.1rem 0 1.7rem;
  }

  .table-caption {
    display: flex;
    flex-wrap: wrap;
    align-items: baseline;
    gap: 0.15rem 0.45rem;
    margin-bottom: 0.85rem;
    font-family: var(--font-sans);
    font-size: 0.87rem;
    font-weight: 500;
    line-height: 1.5;
    color: var(--ink-2);
  }

  .table-caption b {
    font-weight: 700;
    color: var(--brand);
  }

  .table-scroll {
    overflow-x: auto;
    border: 1px solid var(--line);
    border-radius: var(--radius-md);
    background: var(--surface);
    box-shadow: var(--shadow-sm);
    -webkit-overflow-scrolling: touch;
    overscroll-behavior-x: contain;
  }

  .table-scroll:focus-visible {
    outline: none;
    box-shadow: var(--focus);
  }

  table {
    width: 100%;
    min-width: 680px;
    border-collapse: collapse;
    font-family: var(--font-sans);
    font-size: 0.845rem;
    line-height: 1.58;
    color: var(--ink-2);
    text-align: left;
  }

  thead th {
    padding: 0.95rem 1rem;
    background: var(--btn-bg);
    color: var(--btn-fg);
    font-size: 0.71rem;
    font-weight: 700;
    letter-spacing: 0.055em;
    line-height: 1.4;
    text-transform: uppercase;
    vertical-align: bottom;
  }

  thead th:first-child {
    width: 34%;
  }

  thead th:nth-child(2) {
    width: 30%;
  }

  thead th:nth-child(3) {
    width: 36%;
  }

  tbody td {
    padding: 0.95rem 1rem;
    border-top: 1px solid var(--line);
    vertical-align: top;
  }

  tbody tr:nth-child(even) {
    background: color-mix(in srgb, var(--surface-2) 55%, transparent);
  }

  tbody tr:hover {
    background: var(--brand-soft-2);
  }

  tbody td:first-child {
    font-weight: 600;
    color: var(--ink);
  }

  .table-hint {
    display: none;
    align-items: center;
    gap: 0.4rem;
    margin-top: 0.65rem;
    font-size: 0.74rem;
    font-weight: 500;
    color: var(--ink-3);
  }

  @media (max-width: 760px) {
    .table-hint {
      display: flex;
    }

    .table-caption {
      font-size: 0.82rem;
    }
  }
</style>
