import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# 1. ÁREA DE EDIÇÃO DE TEXTOS (Altere os valores abaixo conforme desejar)
# ==============================================================================
TEXTOS = {
    # Textos da Página Streamlit
    "TITULO_PAGINA": "Construtor Visual Interativo",
    "TITULO_APP": "🧩 Construtor Visual Avançado",
    "INSTRUCOES": "**Instruções:** Adicione figuras. Arraste as bordas azuis para conectar. **Clique em figuras ou linhas para editar suas cores, espessuras e transparência.**",
    
    # Botões da Barra de Ferramentas
    "BTN_RETANGULO": "⬜ Retângulo",
    "BTN_LOSANGO": "🔷 Losango",
    "BTN_CIRCULO": "⚪ Círculo",
    "BTN_PARALELOGRAMO": "▱ Paralelogramo",
    "BTN_IMAGEM": "🖼️ Inserir Imagem",
    
    "BTN_ABRIR": "📂 Abrir",
    "BTN_SALVAR": "💾 Salvar Projeto",
    "BTN_IMG_EXPORT": "📸 Salvar Imagem",
    "BTN_PDF_EXPORT": "📄 Salvar PDF",
    "BTN_LIMPAR": "🗑 Limpar Tudo",
    
    # Textos da Barra Lateral (Shapes)
    "TITULO_SIDEBAR_SHAPE": "Propriedades da Figura",
    "LBL_BG_COR": "Cor de Fundo",
    "LBL_BORDER_COR": "Cor da Borda",
    "LBL_OPACITY": "Transparência",
    "LBL_LINK": "Link (URL)",
    "PLACEHOLDER_LINK": "ex: https://google.com",
    "BTN_ACESSAR_LINK": "🌐 Acessar Link",
    "BTN_EXCLUIR_FIGURA": "🗑 Excluir Figura",

    # Textos da Barra Lateral (Conexões)
    "TITULO_SIDEBAR_CONN": "Propriedades da Linha",
    "LBL_LINE_COR": "Cor da Linha",
    "LBL_LINE_THICKNESS": "Espessura",
    "BTN_EXCLUIR_LINHA": "🗑 Excluir Linha",
    
    # Textos Padrão
    "TEXTO_NOVO_TOPICO": "Novo Tópico"
}

# ==============================================================================
# 2. CÓDIGO CSS (Estilos e Visual)
# ==============================================================================
CSS = """
<style>
  * { box-sizing: border-box; }
  body { margin:0; font-family: 'Segoe UI', sans-serif; background: #f8f9fa; overflow: hidden; }
  
  #toolbar {
    background: #fff; padding: 10px 20px; border-bottom: 1px solid #dee2e6;
    display: flex; gap: 10px; align-items: center; flex-wrap: wrap;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05); z-index: 100;
  }
  button, .action-btn {
    background: #f8f9fa; border: 1px solid #ced4da; border-radius: 8px;
    padding: 8px 14px; cursor: pointer; font-weight: 600; font-size: 13px;
    transition: all 0.2s; color: #333; display: flex; align-items: center; justify-content: center;
  }
  button:hover, .action-btn:hover { background: #e9ecef; border-color: #adb5bd; }
  .spacer { flex-grow: 1; }
  .danger-btn { background: #f8d7da; color: #842029; border-color: #f5c2c7; width: 100%; margin-top: 10px;}
  .danger-btn:hover { background: #f1aeb5; }
  .save-btn { background: #d1e7dd; color: #0f5132; border-color: #badbcc; }
  .save-btn:hover { background: #c1e1c5; }
  .img-btn { background: #e0cffc; color: #431487; border-color: #d1bafb; }
  .img-btn:hover { background: #cbb2f9; }
  .pdf-btn { background: #cfe2ff; color: #084298; border-color: #b6d4fe; }
  .pdf-btn:hover { background: #9ec5fe; }

  #canvas-wrapper {
    width: 100%; height: 85vh; overflow: auto; position: relative;
    background-color: #e9ecef;
    background-image: radial-gradient(#adb5bd 1px, transparent 1px);
    background-size: 20px 20px;
  }
  #canvas-inner { position: relative; width: 3000px; height: 2000px; }
  
  #svg-layer { position: absolute; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 1; }
  
  .shape { position: absolute; display: flex; align-items: center; justify-content: center; cursor: grab; user-select: none; z-index: 2; }
  .shape:active { cursor: grabbing; }
  .shape.selected { z-index: 10; filter: drop-shadow(0 0 4px #0d6efd) drop-shadow(0 4px 12px rgba(0,0,0,0.15)); }
  
  .shape-bg { position: absolute; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: -1; }
  
  .content {
    width: 90%; height: 90%; display: flex; align-items: center; justify-content: center;
    text-align: center; word-break: break-word; font-size: 14px; color: #333;
    padding: 5px; pointer-events: auto; outline: none; font-weight: 600;
  }
  .content[contenteditable="true"] { cursor: text; background: rgba(255,255,255,0.85); border-radius: 4px; box-shadow: 0 0 5px rgba(0,0,0,0.2); }
  
  .resize-handle {
    position: absolute; bottom: -6px; right: -6px; width: 14px; height: 14px;
    background: #0d6efd; border: 2px solid #fff; border-radius: 50%;
    cursor: nwse-resize; z-index: 20; display: none;
  }
  .shape.selected .resize-handle { display: block; }

  .port {
    position: absolute; width: 12px; height: 12px; background: #fff; border: 2px solid #0d6efd; border-radius: 50%; z-index: 20;
    opacity: 0; transition: opacity 0.2s; cursor: crosshair;
  }
  .shape.selected .port { opacity: 1; }
  .port.top { top: -6px; left: 50%; transform: translateX(-50%); }
  .port.bottom { bottom: -6px; left: 50%; transform: translateX(-50%); }
  .port.left { left: -6px; top: 50%; transform: translateY(-50%); }
  .port.right { right: -6px; top: 50%; transform: translateY(-50%); }

  .link-icon {
    position: absolute; top: -10px; right: -10px; width: 26px; height: 26px;
    background: #0d6efd; color: #fff; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 12px;
    cursor: pointer; z-index: 30; box-shadow: 0 2px 5px rgba(0,0,0,0.2); transition: transform 0.1s;
  }
  .link-icon:hover { transform: scale(1.1); background: #0b5ed7; }

  #sidebar {
    position: fixed; right: 20px; top: 80px; width: 260px; background: white; border-radius: 10px; padding: 20px; display: none; box-shadow: 0 8px 24px rgba(0,0,0,0.1); z-index: 50; max-height: 80vh; overflow-y: auto;
  }
  #sidebar h3 { margin: 0 0 15px 0; font-size: 16px; color: #333; border-bottom: 1px solid #eee; padding-bottom: 10px; }
  #sidebar label { font-size: 12px; color: #888; font-weight: 600; text-transform: uppercase; margin-bottom: 5px; display: block; }
  #sidebar input[type="color"] { width: 100%; height: 35px; border: none; border-radius: 5px; cursor: pointer; padding: 0; }
  #sidebar input[type="text"] { width: 100%; padding: 8px; border: 1px solid #ccc; border-radius: 5px; font-size: 13px; }
  #sidebar input[type="range"] { width: 100%; }
  
  .prop-group { margin-bottom: 12px; }

  .edge-path { fill: none; pointer-events: none; }
  .edge-path.selected { filter: drop-shadow(0 0 6px rgba(13, 110, 253, 0.8)); }
  .hit-area { stroke: transparent; stroke-width: 20; fill: none; cursor: pointer; pointer-events: stroke; }
</style>
"""

# ==============================================================================
# 3. CÓDIGO HTML (Estrutura da UI)
# ==============================================================================
HTML_BODY = """
<div id="toolbar">
  <button onclick="addShape('rect')">%%BTN_RETANGULO%%</button>
  <button onclick="addShape('diamond')">%%BTN_LOSANGO%%</button>
  <button onclick="addShape('circle')">%%BTN_CIRCULO%%</button>
  <button onclick="addShape('parallelogram')">%%BTN_PARALELOGRAMO%%</button>
  <button class="img-btn" onclick="triggerImageUpload()">%%BTN_IMAGEM%%</button>
  <input type="file" id="imageUpload" accept="image/*" style="display:none" onchange="handleImageUpload(event)">
  
  <div class="spacer"></div>
  
  <label class="action-btn">
    %%BTN_ABRIR%%
    <input type="file" id="loadJson" accept=".json" style="display:none" onchange="importJSON(event)">
  </label>
  <button class="save-btn" onclick="exportJSON()">%%BTN_SALVAR%%</button>
  <button class="save-btn" onclick="exportImage()">%%BTN_IMG_EXPORT%%</button>
  <button class="pdf-btn" onclick="exportPDF()">%%BTN_PDF_EXPORT%%</button>
  <button class="danger-btn" style="width:auto; margin:0;" onclick="clearAll()">%%BTN_LIMPAR%%</button>
</div>

<div id="canvas-wrapper">
  <div id="canvas-inner">
    <svg id="svg-layer">
      <defs id="dynamic-defs"></defs>
      <g id="lines-group"></g>
    </svg>
    <div id="shapes-layer"></div>
  </div>
</div>

<div id="sidebar">
  <div id="sidebar-shape" style="display: none; flex-direction: column;">
    <h3>%%TITULO_SIDEBAR_SHAPE%%</h3>
    <div class="prop-group">
      <label>%%LBL_BG_COR%%</label>
      <input type="color" id="propBgColor" oninput="updateShapeProp('bgColor', this.value)" />
    </div>
    <div class="prop-group">
      <label>%%LBL_BORDER_COR%%</label>
      <input type="color" id="propBorderColor" oninput="updateShapeProp('borderColor', this.value)" />
    </div>
    <div class="prop-group">
      <label>%%LBL_OPACITY%%</label>
      <input type="range" id="propOpacity" min="0.1" max="1.0" step="0.1" oninput="updateShapeProp('opacity', this.value)" />
    </div>
    <div class="prop-group">
      <label>%%LBL_LINK%%</label>
      <input type="text" id="propLink" onblur="updateShapeProp('link', this.value)" placeholder="%%PLACEHOLDER_LINK%%" />
      <button class="action-btn" style="width: 100%; margin-top: 8px;" onclick="openSelectedLink()">%%BTN_ACESSAR_LINK%%</button>
    </div>
    <button class="danger-btn" onclick="deleteSelected()">%%BTN_EXCLUIR_FIGURA%%</button>
  </div>

  <div id="sidebar-conn" style="display: none; flex-direction: column;">
    <h3>%%TITULO_SIDEBAR_CONN%%</h3>
    <div class="prop-group">
      <label>%%LBL_LINE_COR%%</label>
      <input type="color" id="propLineColor" oninput="updateConnProp('color', this.value)" />
    </div>
    <div class="prop-group">
      <label>%%LBL_LINE_THICKNESS%%</label>
      <input type="range" id="propLineThickness" min="1" max="10" step="0.5" oninput="updateConnProp('thickness', this.value)" />
    </div>
    <div class="prop-group">
      <label>%%LBL_OPACITY%%</label>
      <input type="range" id="propLineOpacity" min="0.1" max="1.0" step="0.1" oninput="updateConnProp('opacity', this.value)" />
    </div>
    <button class="danger-btn" onclick="deleteSelected()">%%BTN_EXCLUIR_LINHA%%</button>
  </div>
</div>
"""

# ==============================================================================
# 4. CÓDIGO JAVASCRIPT (Lógica de Interação e Exportação)
# ==============================================================================
JS_SCRIPT = """
<script>
  let shapes = [];
  let connections = [];
  
  let selectedId = null;
  let selectedType = null; // 'shape' ou 'conn'
  
  let actionState = null; 
  let dragData = {};
  
  const canvasInner = document.getElementById('canvas-inner');
  const shapesLayer = document.getElementById('shapes-layer');
  const linesGroup = document.getElementById('lines-group');
  const sidebar = document.getElementById('sidebar');
  const sidebarShape = document.getElementById('sidebar-shape');
  const sidebarConn = document.getElementById('sidebar-conn');
  const canvasWrapper = document.getElementById('canvas-wrapper');
  const dynamicDefs = document.getElementById('dynamic-defs');

  // Gerador de ID Único
  const generateId = (prefix) => prefix + '_' + Date.now() + Math.floor(Math.random()*1000);

  function getMousePos(e) {
    const rect = canvasInner.getBoundingClientRect();
    return { x: e.clientX - rect.left, y: e.clientY - rect.top };
  }

  function addShape(type) {
    const id = generateId('shape');
    const shape = {
      id, type, x: 150 + Math.random() * 100, y: 150 + Math.random() * 100,
      width: type === 'circle' ? 100 : 160, height: type === 'circle' ? 100 : 80,
      text: '%%TEXTO_NOVO_TOPICO%%', 
      bgColor: '#ffffff', borderColor: '#495057', opacity: 1.0, 
      link: '', imgData: null
    };
    shapes.push(shape);
    renderShapes();
    selectShape(id);
  }

  function triggerImageUpload() { document.getElementById('imageUpload').click(); }

  function handleImageUpload(e) {
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = function(event) {
      const id = generateId('shape');
      shapes.push({ 
        id, type: 'image', x: 200, y: 200, width: 180, height: 180, 
        text: '', bgColor: 'none', borderColor: 'transparent', opacity: 1.0, 
        link: '', imgData: event.target.result 
      });
      renderShapes();
      selectShape(id);
    };
    reader.readAsDataURL(file);
    e.target.value = '';
  }

  function getShapeSVG(s) {
    const stroke = s.borderColor || "#495057"; 
    const sw = "2.5";
    if (s.type === 'rect') return `<rect width="100%" height="100%" rx="8" fill="${s.bgColor}" stroke="${stroke}" stroke-width="${sw}"/>`;
    if (s.type === 'diamond') return `<polygon points="50,2 98,50 50,98 2,50" preserveAspectRatio="none" fill="${s.bgColor}" stroke="${stroke}" stroke-width="${sw}"/>`;
    if (s.type === 'circle') return `<ellipse cx="50" cy="50" rx="48" ry="48" preserveAspectRatio="none" fill="${s.bgColor}" stroke="${stroke}" stroke-width="${sw}"/>`;
    if (s.type === 'parallelogram') return `<polygon points="20,2 98,2 80,98 2,98" preserveAspectRatio="none" fill="${s.bgColor}" stroke="${stroke}" stroke-width="${sw}"/>`;
    if (s.type === 'image') return `<image href="${s.imgData}" width="100%" height="100%" preserveAspectRatio="none"/><rect width="100%" height="100%" fill="none" stroke="${stroke}" stroke-width="${sw}"/>`;
    return '';
  }

  function renderShapes() {
    shapesLayer.innerHTML = '';
    shapes.forEach(s => {
      const el = document.createElement('div');
      el.className = 'shape ' + s.type;
      if (selectedType === 'shape' && s.id === selectedId) el.classList.add('selected');
      
      el.style.left = s.x + 'px'; el.style.top = s.y + 'px';
      el.style.width = s.width + 'px'; el.style.height = s.height + 'px';
      el.style.opacity = s.opacity !== undefined ? s.opacity : 1.0;
      el.dataset.id = s.id;

      const linkHtml = s.link ? `<div class="link-icon" onmousedown="event.stopPropagation()" onclick="window.open('${s.link.startsWith('http') ? s.link : 'https://'+s.link}', '_blank')">🔗</div>` : '';

      el.innerHTML = `
        <div class="shape-bg"><svg width="100%" height="100%" viewBox="0 0 100 100" preserveAspectRatio="none">${getShapeSVG(s)}</svg></div>
        <div class="content"></div>
        ${linkHtml}
        <div class="port top" onmousedown="startConnect(event, '${s.id}', 'top')"></div>
        <div class="port bottom" onmousedown="startConnect(event, '${s.id}', 'bottom')"></div>
        <div class="port left" onmousedown="startConnect(event, '${s.id}', 'left')"></div>
        <div class="port right" onmousedown="startConnect(event, '${s.id}', 'right')"></div>
        <div class="resize-handle" onmousedown="startResize(event, '${s.id}')"></div>
      `;
      
      const contentEl = el.querySelector('.content');
      contentEl.innerText = s.text;

      el.addEventListener('mousedown', (e) => {
        if (e.target.classList.contains('content') && e.target.isContentEditable) return;
        if (!e.target.classList.contains('port') && !e.target.classList.contains('resize-handle') && !e.target.classList.contains('link-icon')) {
          startDrag(e, s.id);
        }
      });

      contentEl.addEventListener('dblclick', function(e) {
        e.stopPropagation(); this.contentEditable = "true"; this.focus();
        document.execCommand('selectAll', false, null);
      });
      
      contentEl.addEventListener('blur', function() {
        this.contentEditable = "false";
        const shape = shapes.find(sh => sh.id === s.id);
        if (shape) shape.text = this.innerText;
      });

      contentEl.addEventListener('mousedown', (e) => { if (e.target.isContentEditable) e.stopPropagation(); });
      shapesLayer.appendChild(el);
    });
    renderConnections();
  }

  function getPortCoords(shape, portName) {
    const offset = 4;
    switch(portName) {
      case 'top': return { x: shape.x + shape.width/2, y: shape.y - offset };
      case 'bottom': return { x: shape.x + shape.width/2, y: shape.y + shape.height + offset };
      case 'left': return { x: shape.x - offset, y: shape.y + shape.height/2 };
      case 'right': return { x: shape.x + shape.width + offset, y: shape.y + shape.height/2 };
    }
  }

  function getControlPoint(p, port) {
    const tension = 80;
    let x = p.x, y = p.y;
    if (port === 'right') x = p.x + tension;
    if (port === 'left') x = p.x - tension;
    if (port === 'top') y = p.y - tension;
    if (port === 'bottom') y = p.y + tension;
    return { x, y };
  }

  function renderConnections() {
    linesGroup.innerHTML = '';
    let defsHTML = '';
    
    // Constrói os marcadores e os caminhos (paths)
    connections.forEach((conn) => {
      const s1 = shapes.find(s => s.id === conn.source);
      const s2 = shapes.find(s => s.id === conn.target);
      if (!s1 || !s2) return;
      
      const p1 = getPortCoords(s1, conn.sourcePort);
      const p2 = getPortCoords(s2, conn.targetPort);
      const c1 = getControlPoint(p1, conn.sourcePort);
      const c2 = getControlPoint(p2, conn.targetPort);

      const path = `M ${p1.x},${p1.y} C ${c1.x},${c1.y} ${c2.x},${c2.y} ${p2.x},${p2.y}`;
      
      const color = conn.color || '#495057';
      const thickness = conn.thickness || 2.5;
      const opacity = conn.opacity !== undefined ? conn.opacity : 1.0;
      
      // Cria marcador de seta único para esta cor
      const markerId = `arrow_${conn.id}`;
      defsHTML += `<marker id="${markerId}" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" fill="${color}" /></marker>`;

      // Hit Area (Invisível para facilitar o clique)
      const hitArea = document.createElementNS("http://www.w3.org/2000/svg", "path");
      hitArea.setAttribute("d", path); hitArea.setAttribute("class", "hit-area");
      hitArea.addEventListener('mousedown', (e) => { 
        e.stopPropagation(); 
        selectConnection(conn.id); 
      });

      // Linha Visível
      const pathEl = document.createElementNS("http://www.w3.org/2000/svg", "path");
      pathEl.setAttribute("d", path); 
      pathEl.setAttribute("class", "edge-path" + (selectedType === 'conn' && selectedId === conn.id ? " selected" : "")); 
      pathEl.setAttribute("stroke", color);
      pathEl.setAttribute("stroke-width", thickness);
      pathEl.style.opacity = opacity;
      pathEl.setAttribute("marker-end", `url(#${markerId})`);

      linesGroup.appendChild(hitArea); 
      linesGroup.appendChild(pathEl);
    });
    
    dynamicDefs.innerHTML = defsHTML;
  }

  function selectShape(id) {
    selectedId = id; selectedType = 'shape';
    const shape = shapes.find(s => s.id === id);
    if (shape) {
      sidebar.style.display = 'block';
      sidebarShape.style.display = 'flex'; sidebarConn.style.display = 'none';
      
      document.getElementById('propBgColor').value = shape.bgColor !== 'none' ? shape.bgColor : '#ffffff';
      document.getElementById('propBorderColor').value = shape.borderColor || '#495057';
      document.getElementById('propOpacity').value = shape.opacity !== undefined ? shape.opacity : 1.0;
      document.getElementById('propLink').value = shape.link || '';
    }
    renderShapes();
  }
  
  function selectConnection(id) {
    selectedId = id; selectedType = 'conn';
    const conn = connections.find(c => c.id === id);
    if (conn) {
      sidebar.style.display = 'block';
      sidebarShape.style.display = 'none'; sidebarConn.style.display = 'flex';
      
      document.getElementById('propLineColor').value = conn.color || '#495057';
      document.getElementById('propLineThickness').value = conn.thickness || 2.5;
      document.getElementById('propLineOpacity').value = conn.opacity !== undefined ? conn.opacity : 1.0;
    }
    renderShapes(); // re-render para atualizar o visual de seleção
  }

  function deselect() {
    selectedId = null; selectedType = null;
    sidebar.style.display = 'none';
    renderShapes();
  }

  function updateShapeProp(field, value) {
    const shape = shapes.find(s => s.id === selectedId);
    if (shape) { shape[field] = value; renderShapes(); }
  }
  
  function updateConnProp(field, value) {
    const conn = connections.find(c => c.id === selectedId);
    if (conn) { conn[field] = value; renderConnections(); }
  }

  function openSelectedLink() {
    const shape = shapes.find(s => s.id === selectedId);
    if (shape && shape.link) {
      const url = shape.link.startsWith('http') ? shape.link : 'https://' + shape.link;
      window.open(url, '_blank');
    }
  }

  function deleteSelected() {
    if (!selectedId) return;
    if (selectedType === 'shape') {
      shapes = shapes.filter(s => s.id !== selectedId);
      connections = connections.filter(c => c.source !== selectedId && c.target !== selectedId);
    } else if (selectedType === 'conn') {
      connections = connections.filter(c => c.id !== selectedId);
    }
    deselect(); 
  }
  
  function clearAll() { shapes = []; connections = []; deselect(); }

  // Funções de Exportação com Nomenclatura Ativa
  function exportJSON() {
    if (shapes.length === 0) return alert("Nenhuma figura para salvar.");
    let filename = prompt("Digite o nome do arquivo:", "meu_projeto");
    if (!filename) return; // Cancela se o usuário fechar
    
    const dataStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify({ shapes, connections }));
    const a = document.createElement('a'); a.href = dataStr; a.download = filename + ".json"; a.click();
  }

  function importJSON(event) {
    const file = event.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = function(e) {
      try {
        const data = JSON.parse(e.target.result);
        
        // Garante compatibilidade com arquivos JSON antigos
        shapes = (data.shapes || []).map(s => ({
            ...s,
            borderColor: s.borderColor || '#495057',
            opacity: s.opacity !== undefined ? s.opacity : 1.0
        }));
        
        connections = (data.connections || []).map(c => ({
            ...c,
            id: c.id || generateId('conn'), // injeta ID se não existir
            color: c.color || '#495057',
            thickness: c.thickness || 2.5,
            opacity: c.opacity !== undefined ? c.opacity : 1.0
        }));
        
        deselect();
      } catch (err) { alert("Erro ao ler JSON."); }
    };
    reader.readAsText(file); event.target.value = '';
  }

  async function exportImage() {
    deselect(); if (shapes.length === 0) return alert("Nenhuma figura para salvar.");
    let filename = prompt("Digite o nome do arquivo da imagem:", "meu_mapa");
    if (!filename) return;

    const { minX, minY, cropWidth, cropHeight } = getBoundingBox();
    const canvas = await html2canvas(canvasInner, { backgroundColor: "#e9ecef", x: minX, y: minY, width: cropWidth, height: cropHeight, useCORS: true });
    const a = document.createElement('a'); a.download = filename + '.png'; a.href = canvas.toDataURL(); a.click();
  }

  async function exportPDF() {
    deselect(); if (shapes.length === 0) return alert("Nenhuma figura para salvar.");
    let filename = prompt("Digite o nome do arquivo PDF:", "mapa_interativo");
    if (!filename) return;
    
    const { minX, minY, cropWidth, cropHeight } = getBoundingBox();
    const scaleFactor = 3; 
    const canvas = await html2canvas(canvasInner, { 
        backgroundColor: "#e9ecef", x: minX, y: minY, 
        width: cropWidth, height: cropHeight, scale: scaleFactor, useCORS: true 
    });
    
    const imgData = canvas.toDataURL("image/png", 1.0);
    const { jsPDF } = window.jspdf;
    const doc = new jsPDF({ orientation: cropWidth > cropHeight ? "l" : "p", unit: "px", format: [cropWidth, cropHeight] });

    doc.addImage(imgData, 'PNG', 0, 0, cropWidth, cropHeight, undefined, 'FAST');

    shapes.forEach(s => {
      if (s.link) {
        const url = s.link.startsWith('http') ? s.link : 'https://' + s.link;
        doc.link(s.x - minX, s.y - minY, s.width, s.height, { url: url });
      }
    });

    doc.save(filename + ".pdf");
  }

  function getBoundingBox() {
    const pad = 60;
    let minX = Math.min(...shapes.map(s => s.x)); let minY = Math.min(...shapes.map(s => s.y));
    let maxX = Math.max(...shapes.map(s => s.x + s.width)); let maxY = Math.max(...shapes.map(s => s.y + s.height));
    minX = Math.max(0, minX - pad); minY = Math.max(0, minY - pad);
    return { minX, minY, cropWidth: (maxX - minX) + (pad * 2), cropHeight: (maxY - minY) + (pad * 2) };
  }

  function startDrag(e, id) {
    e.preventDefault(); if (selectedId !== id) selectShape(id); actionState = 'drag';
    const shape = shapes.find(s => s.id === id); const pos = getMousePos(e);
    dragData = { id, startX: pos.x, startY: pos.y, origX: shape.x, origY: shape.y };
    document.addEventListener('mousemove', onMouseMove); document.addEventListener('mouseup', onMouseUp);
  }

  function startResize(e, id) {
    e.preventDefault(); e.stopPropagation(); actionState = 'resize';
    const shape = shapes.find(s => s.id === id); const pos = getMousePos(e);
    dragData = { id, startX: pos.x, startY: pos.y, startW: shape.width, startH: shape.height };
    document.addEventListener('mousemove', onMouseMove); document.addEventListener('mouseup', onMouseUp);
  }

  function startConnect(e, sourceId, sourcePort) {
    e.preventDefault(); e.stopPropagation(); actionState = 'connect'; dragData = { sourceId, sourcePort };
    
    // Gerar marcador dinâmico azul temporário para o momento de arrastar
    const defs = document.getElementById('dynamic-defs');
    defs.innerHTML += `<marker id="temp_arrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M 0 0 L 10 5 L 0 10 z" fill="#0d6efd" /></marker>`;
    
    const tempLine = document.createElementNS("http://www.w3.org/2000/svg", "path");
    tempLine.setAttribute("id", "temp-line"); tempLine.setAttribute("class", "edge-path");
    tempLine.setAttribute("stroke", "#0d6efd"); tempLine.setAttribute("stroke-dasharray", "6,6");
    tempLine.setAttribute("stroke-width", "2.5");
    tempLine.setAttribute("marker-end", "url(#temp_arrow)");
    linesGroup.appendChild(tempLine);
    
    document.addEventListener('mousemove', onMouseMove); document.addEventListener('mouseup', onMouseUp);
  }

  function onMouseMove(e) {
    const pos = getMousePos(e);
    if (actionState === 'drag') {
      const dx = pos.x - dragData.startX; const dy = pos.y - dragData.startY;
      const shape = shapes.find(s => s.id === dragData.id);
      shape.x = Math.max(0, dragData.origX + dx); shape.y = Math.max(0, dragData.origY + dy);
      const el = shapesLayer.querySelector(`[data-id="${dragData.id}"]`);
      if (el) { el.style.left = shape.x + 'px'; el.style.top = shape.y + 'px'; }
      renderConnections();
    } else if (actionState === 'resize') {
      const shape = shapes.find(s => s.id === dragData.id);
      shape.width = Math.max(50, dragData.startW + (pos.x - dragData.startX)); shape.height = Math.max(40, dragData.startH + (pos.y - dragData.startY));
      const el = shapesLayer.querySelector(`[data-id="${dragData.id}"]`);
      if (el) { el.style.width = shape.width + 'px'; el.style.height = shape.height + 'px'; }
      renderConnections();
    } else if (actionState === 'connect') {
      const s1 = shapes.find(s => s.id === dragData.sourceId); const p1 = getPortCoords(s1, dragData.sourcePort);
      let p2 = pos; let tempTargetPort = 'left';
      const targetEl = document.elementFromPoint(e.clientX, e.clientY)?.closest('.shape');
      if (targetEl && targetEl.dataset.id !== dragData.sourceId) {
        const targetShape = shapes.find(s => s.id === targetEl.dataset.id);
        const cx = targetShape.x + targetShape.width / 2; const cy = targetShape.y + targetShape.height / 2;
        const dx = pos.x - cx; const dy = pos.y - cy;
        tempTargetPort = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 'right' : 'left') : (dy > 0 ? 'bottom' : 'top');
        p2 = getPortCoords(targetShape, tempTargetPort);
      } else {
        const dx = pos.x - (s1.x + s1.width/2); const dy = pos.y - (s1.y + s1.height/2);
        tempTargetPort = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 'left' : 'right') : (dy > 0 ? 'top' : 'bottom');
      }
      const c1 = getControlPoint(p1, dragData.sourcePort); const c2 = getControlPoint(p2, tempTargetPort);
      const path = `M ${p1.x},${p1.y} C ${c1.x},${c1.y} ${c2.x},${c2.y} ${p2.x},${p2.y}`;
      const tempLine = document.getElementById('temp-line'); if (tempLine) tempLine.setAttribute('d', path);
    }
  }

  function onMouseUp(e) {
    if (actionState === 'connect') {
      const tempLine = document.getElementById('temp-line'); if (tempLine) tempLine.remove();
      const targetEl = document.elementFromPoint(e.clientX, e.clientY)?.closest('.shape');
      if (targetEl) {
        const targetId = targetEl.dataset.id;
        if (targetId !== dragData.sourceId) {
          const targetShape = shapes.find(s => s.id === targetId);
          const cx = targetShape.x + targetShape.width / 2; const cy = targetShape.y + targetShape.height / 2;
          let targetPort = 'left'; const dx = getMousePos(e).x - cx; const dy = getMousePos(e).y - cy;
          if (Math.abs(dx) > Math.abs(dy)) targetPort = dx > 0 ? 'right' : 'left'; else targetPort = dy > 0 ? 'bottom' : 'top';
          
          // Adiciona a conexão com ID próprio e propriedades padrão
          connections.push({ 
              id: generateId('conn'),
              source: dragData.sourceId, sourcePort: dragData.sourcePort, 
              target: targetId, targetPort: targetPort,
              color: '#495057', thickness: 2.5, opacity: 1.0
          });
        }
      }
    }
    actionState = null; dragData = {};
    document.removeEventListener('mousemove', onMouseMove); document.removeEventListener('mouseup', onMouseUp);
    renderConnections();
  }

  canvasInner.addEventListener('mousedown', (e) => {
    if (e.target === canvasInner || e.target === canvasWrapper || e.target.tagName === 'svg' || e.target.tagName === 'g') deselect();
  });

  document.addEventListener('keydown', (e) => {
    if (e.target.isContentEditable || e.target.tagName === 'INPUT') return; 
    if ((e.key === 'Delete' || e.key === 'Backspace') && selectedId && actionState === null) deleteSelected();
  });
</script>
"""

# ==============================================================================
# 5. MONTAGEM FINAL DO HTML E RENDERIZAÇÃO STREAMLIT
# ==============================================================================

html_code = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
{CSS}
</head>
<body>
{HTML_BODY}
{JS_SCRIPT}
</body>
</html>
"""

for chave, valor in TEXTOS.items():
    html_code = html_code.replace(f"%%{chave}%%", valor)

st.set_page_config(page_title=TEXTOS["TITULO_PAGINA"], layout="wide")
st.title(TEXTOS["TITULO_APP"])
st.markdown(TEXTOS["INSTRUCOES"])

components.html(html_code, height=850, scrolling=False)