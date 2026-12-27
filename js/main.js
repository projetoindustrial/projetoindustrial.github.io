// Projeto Industrial - Scripts principais

document.addEventListener('DOMContentLoaded', () => {
  // Elementos
  const sidebar = document.getElementById('sidebar');
  const sidebarOverlay = document.getElementById('sidebarOverlay');
  const menuToggle = document.getElementById('menuToggle');
  const sidebarClose = document.getElementById('sidebarClose');
  const themeToggle = document.getElementById('themeToggle');

  // ===== Sidebar Mobile =====
  function openSidebar() {
    sidebar.classList.add('open');
    sidebarOverlay.classList.add('active');
    document.body.style.overflow = 'hidden';
  }

  function closeSidebar() {
    sidebar.classList.remove('open');
    sidebarOverlay.classList.remove('active');
    document.body.style.overflow = '';
  }

  if (menuToggle) {
    menuToggle.addEventListener('click', openSidebar);
  }

  if (sidebarClose) {
    sidebarClose.addEventListener('click', closeSidebar);
  }

  if (sidebarOverlay) {
    sidebarOverlay.addEventListener('click', closeSidebar);
  }

  // Fechar sidebar ao clicar em um link (mobile)
  const navItems = document.querySelectorAll('.nav-item');
  navItems.forEach(item => {
    item.addEventListener('click', () => {
      if (window.innerWidth <= 768) {
        closeSidebar();
      }
    });
  });

  // ===== Tema Claro / Escuro =====
  function getPreferredTheme() {
    let saved = null;
    try { saved = localStorage.getItem('theme'); } catch (e) {}
    if (saved === 'dark' || saved === 'light') return saved;
    return window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
  }

  function setTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    try { localStorage.setItem('theme', theme); } catch (e) {}
  }

  // Aplicar tema inicial
  setTheme(getPreferredTheme());

  if (themeToggle) {
    themeToggle.addEventListener('click', () => {
      const current = document.documentElement.getAttribute('data-theme');
      const next = current === 'light' ? 'dark' : 'light';
      setTheme(next);
    });
  }

  // ===== Atalho de busca (⌘K / Ctrl+K) =====
  document.addEventListener('keydown', (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
      e.preventDefault();
      const searchInput = document.querySelector('.search-bar input');
      if (searchInput) {
        searchInput.focus();
      }
    }
  });

  // ===== Busca do topo: ferramentas do menu (Enter abre a primeira que combina) =====
  const busca = document.querySelector('.search-bar input:not(#globalSearch)');
  if (busca) {
    const itens = Array.from(document.querySelectorAll('.sidebar-nav a.nav-item'));
    const lista = document.createElement('datalist');
    lista.id = 'busca-ferramentas';
    itens.forEach((a) => {
      const o = document.createElement('option');
      o.value = a.textContent.trim();
      if (o.value !== 'Visão geral') lista.appendChild(o);
    });
    document.body.appendChild(lista);
    busca.setAttribute('list', lista.id);
    busca.addEventListener('keydown', (e) => {
      const q = busca.value.trim().toLowerCase();
      if (e.key !== 'Enter' || !q) return;
      const nome = (a) => a.textContent.trim().toLowerCase();
      const alvo = itens.find((a) => nome(a) === q) || itens.find((a) => nome(a).includes(q));
      if (alvo) window.location.href = alvo.href;
    });
  }

  // ===== Busca no menu: mostra só os itens que combinam =====
  const buscaMenu = document.querySelector('.sidebar-search input');
  if (buscaMenu) {
    const semAcento = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
    buscaMenu.addEventListener('input', () => {
      const q = semAcento(buscaMenu.value);
      document.querySelectorAll('.sidebar-nav a.nav-item').forEach((a) => {
        a.style.display = !q || semAcento(a.textContent).includes(q) ? '' : 'none';
      });
      // grupos recolhidos: abre os que têm resultado, esconde os vazios e restaura ao limpar
      document.querySelectorAll('.sidebar-nav details.nav-group').forEach((g) => {
        if (g.dataset.aberto === undefined) g.dataset.aberto = g.open ? '1' : '';
        const achou = [...g.querySelectorAll('a.nav-item')].some((a) => a.style.display !== 'none');
        g.style.display = !q || achou ? '' : 'none';
        g.open = q ? achou : g.dataset.aberto === '1';
        if (!q) delete g.dataset.aberto;
      });
    });
  }

  // ===== Active nav item baseado no scroll (simples) =====
  // Pode ser expandido depois com Intersection Observer
});
