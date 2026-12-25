// Recursos O&G — Catálogo com busca e filtros

(function () {
  let allRecursos = [];
  let filtered = [];
  const PAGE = 24;
  let shown = PAGE;

  const grid = document.getElementById('recursosGrid');
  const emptyState = document.getElementById('emptyState');
  const resultsCount = document.getElementById('resultsCount');
  const totalCount = document.getElementById('totalCount');
  const searchInput = document.getElementById('globalSearch');
  const filterPlataforma = document.getElementById('filterPlataforma');
  const filterTipo = document.getElementById('filterTipo');
  const filterCategoria = document.getElementById('filterCategoria');
  const clearBtn = document.getElementById('clearFilters');
  const resetEmpty = document.getElementById('resetEmpty');
  const tematicasBar = document.getElementById('tematicasBar');
  const moreBox = document.getElementById('moreBox');

  // ===== Load data =====
  async function loadData() {
    try {
      const res = await fetch('data/recursos-og-offshore.json');
      if (!res.ok) throw new Error('Falha ao carregar JSON');
      const data = await res.json();

      allRecursos = data.recursos || [];

      if (totalCount) totalCount.textContent = data.meta?.total || allRecursos.length;

      const catVersao = document.getElementById('catVersao');
      const catData = document.getElementById('catData');
      if (catVersao && data.meta?.versao) catVersao.textContent = data.meta.versao;
      if (catData && /^\d{4}-\d{2}-\d{2}$/.test(data.meta?.data_atualizacao || '')) {
        const [y, m, d] = data.meta.data_atualizacao.split('-');
        catData.textContent = d + '/' + m + '/' + y;
      }

      populateFilters(data.filtros || {});
      applyFilters();
    } catch (err) {
      console.error(err);
      grid.innerHTML = `
        <div class="empty-state">
          <h3>Erro ao carregar recursos</h3>
          <p>Não foi possível carregar os dados agora. Atualize a página em alguns minutos.</p>
        </div>`;
    }
  }

  // ===== Populate select filters =====
  function populateFilters(filtros) {
    const addOptions = (select, items, campo) => {
      if (!select || !items) return;
      // Keep "Todas/Todos"; cada opção mostra quantos recursos do catálogo inteiro ela tem
      items.forEach(item => {
        if (!item) return;
        const n = allRecursos.filter(r => r[campo] === item).length;
        const opt = document.createElement('option');
        opt.value = item;
        opt.textContent = n ? `${item} (${n})` : item;
        select.appendChild(opt);
      });
    };

    addOptions(filterPlataforma, filtros.plataformas, 'plataforma');
    addOptions(filterTipo, filtros.tipos, 'tipo');
    addOptions(filterCategoria, filtros.categorias, 'categoria');
  }

  // ===== Main filter =====
  function applyFilters() {
    shown = PAGE;
    const q = (searchInput?.value || '').trim().toLowerCase();
    const plat = filterPlataforma?.value || '';
    const tipo = filterTipo?.value || '';
    const cat = filterCategoria?.value || '';

    filtered = allRecursos.filter(r => {
      // Thematic

      // Platform
      if (plat && r.plataforma !== plat) return false;

      // Type
      if (tipo && r.tipo !== tipo) return false;

      // Category
      if (cat && r.categoria !== cat) return false;

      // Text search
      if (q) {
        const haystack = [
          r.categoria, r.area, r.tipo, r.plataforma,
          r.observacoes, r.link,
          ...(r.tags || [])
        ].join(' ').toLowerCase();
        if (!haystack.includes(q)) return false;
      }

      return true;
    });

    render();
  }

  // ===== Render cards =====
  function render() {
    if (!grid) return;

    resultsCount.textContent = `${filtered.length} recurso${filtered.length !== 1 ? 's' : ''} encontrado${filtered.length !== 1 ? 's' : ''}` + (filtered.length > shown ? ` · exibindo ${shown}` : '');

    if (filtered.length === 0) {
      grid.innerHTML = '';
      if (moreBox) moreBox.innerHTML = '';
      emptyState.hidden = false;
      return;
    }

    emptyState.hidden = true;

    grid.innerHTML = filtered.slice(0, shown).map(r => {
      const tagsHtml = (r.tags || []).slice(0, 4).map(t =>
        `<span class="recurso-tag">${escapeHtml(t)}</span>`
      ).join('');

      const link = r.link && r.link.startsWith('http') ? r.link : '#';
      const hasLink = link !== '#';

      return `
        <a class="recurso-card" href="${escapeHtml(link)}" target="${hasLink ? '_blank' : '_self'}" rel="noopener noreferrer">
          <div class="recurso-top">
            <span class="recurso-plataforma">${escapeHtml(r.plataforma || '—')}</span>
            <span class="recurso-tipo">${escapeHtml(r.tipo || '')}</span>
          </div>
          <h3>${escapeHtml(r.categoria || r.area || 'Recurso')}</h3>
          ${r.area ? `<div class="recurso-area">${escapeHtml(r.area)}</div>` : ''}
          ${r.observacoes ? `<p class="recurso-obs">${escapeHtml(r.observacoes)}</p>` : ''}
          ${tagsHtml ? `<div class="recurso-tags">${tagsHtml}</div>` : ''}
          ${hasLink ? `<span class="recurso-link">Acessar →</span>` : ''}
        </a>
      `;
    }).join('');

    const rest = filtered.length - Math.min(shown, filtered.length);
    if (moreBox) {
      moreBox.innerHTML = rest > 0 ? `<button type="button" class="btn btn-secondary" id="moreBtn">Mostrar mais ${Math.min(PAGE, rest)} (restam ${rest})</button>` : '';
      const mb = document.getElementById('moreBtn');
      if (mb) mb.addEventListener('click', () => { shown += PAGE; render(); });
    }
  }

  function escapeHtml(str) {
    if (!str) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  // ===== Clear filters =====
  function clearAll() {
    if (searchInput) searchInput.value = '';
    if (filterPlataforma) filterPlataforma.value = '';
    if (filterTipo) filterTipo.value = '';
    if (filterCategoria) filterCategoria.value = '';
    document.querySelectorAll('.tema-chip').forEach(c => c.classList.remove('active'));
    document.querySelector('.tema-chip[data-tema="todos"]')?.classList.add('active');
    applyFilters();
  }

  // ===== Events =====
  searchInput?.addEventListener('input', debounce(applyFilters, 220));
  filterPlataforma?.addEventListener('change', applyFilters);
  filterTipo?.addEventListener('change', applyFilters);
  filterCategoria?.addEventListener('change', applyFilters);
  clearBtn?.addEventListener('click', clearAll);
  resetEmpty?.addEventListener('click', clearAll);

  tematicasBar?.addEventListener('click', (e) => {
    const chip = e.target.closest('.tema-chip');
    if (!chip) return;
    // Links abrem as páginas de tema (regra em paginas_tematicas, ver tema.js); o botão "Todos" só reaplica os filtros
    if (chip.tagName === 'A' && chip.getAttribute('href') && !chip.dataset.tema) {
      return; // allow default navigation
    }
    e.preventDefault();
    document.querySelectorAll('.tema-chip').forEach(c => c.classList.remove('active'));
    chip.classList.add('active');
    applyFilters();
  });

  // Keyboard shortcut already handled in main.js for focus

  function debounce(fn, ms) {
    let t;
    return (...args) => {
      clearTimeout(t);
      t = setTimeout(() => fn(...args), ms);
    };
  }

  // Init
  loadData();
})();
