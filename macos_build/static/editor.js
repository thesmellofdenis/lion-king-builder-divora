let slides = [];
let currentSlideIndex = 0;
let selectedElementId = null;
let isDragging = false;
let dragOffset = { x: 0, y: 0 };
let dragElement = null;

const BG_COLORS = [
    "#0D1B2A", "#1A1A5E", "#2C2C3E",
    "#FFF0A0", "#FFF8DC", "#FFF3E0", "#FFF0C0",
    "#E3F2FD", "#B0E0E6", "#87CEEB",
    "#E8F5E9", "#A5D6A7",
    "#F3E5F5", "#FCE4EC", "#FFF8DC",
    "#FF6B35", "#FFB347", "#E54B1B",
    "#8B4513", "#2E7D32", "#5C2D0A"
];

async function init() {
    const resp = await fetch("/api/slides");
    slides = await resp.json();
    renderSlideList();
    selectSlide(0);
    renderBgColors();
    setupKeyboard();
}

// ============ SLIDE NAVIGATION ============

function renderSlideList() {
    const list = document.getElementById("slide-list");
    list.innerHTML = "";
    slides.forEach((s, i) => {
        const div = document.createElement("div");
        div.className = "slide-thumb" + (i === currentSlideIndex ? " active" : "");
        div.innerHTML = `<span class="thumb-icon">${s.icon || "📄"}</span><span class="thumb-label">${s.title || "Slide " + (i + 1)}</span><span class="thumb-num">${i + 1}</span>`;
        div.onclick = () => selectSlide(i);
        list.appendChild(div);
    });
}

function selectSlide(index) {
    currentSlideIndex = index;
    selectedElementId = null;
    renderSlideList();
    renderCanvas();
    renderProperties();
}

function currentSlide() {
    return slides[currentSlideIndex];
}

// ============ CANVAS RENDERING ============

function renderCanvas() {
    const canvas = document.getElementById("slide-canvas");
    const wrapper = document.getElementById("slide-canvas-wrapper");
    const slide = currentSlide();
    if (!slide) return;

    canvas.style.background = slide.background || "#FFFFFF";
    canvas.innerHTML = "";

    for (const el of slide.elements || []) {
        const dom = createElementDOM(el);
        canvas.appendChild(dom);
    }
}

function createElementDOM(el) {
    const div = document.createElement("div");
    div.className = "canvas-element";
    div.dataset.id = el.id;

    div.style.left = el.x + "%";
    div.style.top = el.y + "%";
    div.style.width = el.width + "%";
    div.style.height = el.height + "%";

    if (el.type === "text") {
        div.classList.add("el-text");
        div.style.fontSize = scaleFont(el.fontSize) + "px";
        div.style.color = el.color || "#000000";
        div.style.fontWeight = el.bold ? "700" : "400";
        div.style.fontStyle = el.italic ? "italic" : "normal";
        div.style.fontFamily = (el.fontFamily || "Open Sans").replace(/'/g, "");
        div.style.textAlign = el.alignment || "left";
        div.style.justifyContent = mapAlignToFlex(el.alignment);
        div.textContent = el.content || "";
    } else if (el.type === "card") {
        div.classList.add("el-card");
        div.style.backgroundColor = el.backgroundColor || "#FFFFFF";
        div.style.borderColor = el.borderColor || "#FFB347";
        div.style.fontSize = scaleFont(el.fontSize) + "px";
        div.style.color = el.color || "#000000";
        div.style.fontWeight = el.bold ? "700" : "400";
        div.style.fontFamily = (el.fontFamily || "Open Sans").replace(/'/g, "");
        div.style.textAlign = el.alignment || "center";
        div.style.flexDirection = "column";
        div.style.justifyContent = "center";
        div.textContent = el.content || "";
    } else if (el.type === "shape") {
        div.classList.add("el-shape");
        div.style.backgroundColor = el.backgroundColor || "#FFB347";
        if (el.shapeType === "oval") {
            div.style.borderRadius = "50%";
        }
    }

    if (el.id === selectedElementId) {
        div.classList.add("selected");
    }

    // Drag
    div.addEventListener("mousedown", (e) => onElementMouseDown(e, el));
    // Double click to edit
    div.addEventListener("dblclick", (e) => startEditing(e, el));
    // Click to select
    div.addEventListener("click", (e) => {
        e.stopPropagation();
        selectElement(el.id);
    });

    return div;
}

function scaleFont(size) {
    return Math.round(size * 0.7);
}

function mapAlignToFlex(align) {
    if (align === "center") return "center";
    if (align === "right") return "flex-end";
    return "flex-start";
}

// ============ ELEMENT SELECTION ============

function selectElement(elId) {
    selectedElementId = elId;
    renderCanvas();
    renderProperties();
}

function deselectAll() {
    selectedElementId = null;
    renderCanvas();
    renderProperties();
}

// ============ INLINE EDITING ============

function startEditing(e, el) {
    if (el.type === "shape") return;
    const dom = document.querySelector(`.canvas-element[data-id="${el.id}"]`);
    if (!dom) return;

    dom.classList.add("editing");
    dom.contentEditable = "true";
    dom.focus();

    const range = document.createRange();
    range.selectNodeContents(dom);
    const sel = window.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);

    const finishEdit = () => {
        dom.contentEditable = "false";
        dom.classList.remove("editing");

        let newContent = dom.textContent;
        el.content = newContent;
        updateElementOnServer(el);
        renderProperties();
    };

    dom.addEventListener("blur", finishEdit, { once: true });
    dom.addEventListener("keydown", (ke) => {
        if (ke.key === "Escape") {
            dom.blur();
        }
    });
}

// ============ DRAG AND DROP ============

function onElementMouseDown(e, el) {
    if (e.target.contentEditable === "true") return;

    e.preventDefault();
    isDragging = true;
    dragElement = el;

    const canvas = document.getElementById("slide-canvas");
    const rect = canvas.getBoundingClientRect();
    const elDom = e.currentTarget;

    const elLeft = parseFloat(elDom.style.left);
    const elTop = parseFloat(elDom.style.top);

    const mousePctX = ((e.clientX - rect.left) / rect.width) * 100;
    const mousePctY = ((e.clientY - rect.top) / rect.height) * 100;

    dragOffset.x = mousePctX - elLeft;
    dragOffset.y = mousePctY - elTop;

    selectElement(el.id);
}

document.addEventListener("mousemove", (e) => {
    if (!isDragging || !dragElement) return;
    e.preventDefault();

    const canvas = document.getElementById("slide-canvas");
    const rect = canvas.getBoundingClientRect();

    const mousePctX = ((e.clientX - rect.left) / rect.width) * 100;
    const mousePctY = ((e.clientY - rect.top) / rect.height) * 100;

    let newX = mousePctX - dragOffset.x;
    let newY = mousePctY - dragOffset.y;

    newX = Math.max(0, Math.min(100 - dragElement.width, newX));
    newY = Math.max(0, Math.min(100 - dragElement.height, newY));

    newX = Math.round(newX * 2) / 2;
    newY = Math.round(newY * 2) / 2;

    dragElement.x = newX;
    dragElement.y = newY;

    const dom = document.querySelector(`.canvas-element[data-id="${dragElement.id}"]`);
    if (dom) {
        dom.style.left = newX + "%";
        dom.style.top = newY + "%";
    }
});

document.addEventListener("mouseup", () => {
    if (isDragging && dragElement) {
        updateElementOnServer(dragElement);
    }
    isDragging = false;
    dragElement = null;
});

// ============ PROPERTIES PANEL ============

function renderProperties() {
    const content = document.getElementById("prop-content");
    const slide = currentSlide();
    if (!slide) return;

    if (!selectedElementId) {
        content.innerHTML = '<p class="hint">Click an element to edit</p>';
        return;
    }

    const el = slide.elements.find(e => e.id === selectedElementId);
    if (!el) {
        content.innerHTML = '<p class="hint">Element not found</p>';
        return;
    }

    let html = "";

    if (el.type === "text" || el.type === "card") {
        html += `
            <div class="prop-field">
                <label>Content</label>
                <textarea oninput="updateElProp('content', this.value)">${el.content || ""}</textarea>
            </div>
        `;
    }

    html += `
        <div class="prop-row">
            <div class="prop-field">
                <label>X %</label>
                <input type="number" value="${el.x}" step="0.5" oninput="updateElProp('x', parseFloat(this.value))">
            </div>
            <div class="prop-field">
                <label>Y %</label>
                <input type="number" value="${el.y}" step="0.5" oninput="updateElProp('y', parseFloat(this.value))">
            </div>
        </div>
        <div class="prop-row">
            <div class="prop-field">
                <label>Width %</label>
                <input type="number" value="${el.width}" step="0.5" oninput="updateElProp('width', parseFloat(this.value))">
            </div>
            <div class="prop-field">
                <label>Height %</label>
                <input type="number" value="${el.height}" step="0.5" oninput="updateElProp('height', parseFloat(this.value))">
            </div>
        </div>
    `;

    if (el.type === "text" || el.type === "card") {
        html += `
            <div class="prop-row">
                <div class="prop-field">
                    <label>Font Size</label>
                    <input type="number" value="${el.fontSize || 16}" oninput="updateElProp('fontSize', parseInt(this.value))">
                </div>
                <div class="prop-field">
                    <label>Align</label>
                    <select onchange="updateElProp('alignment', this.value)">
                        <option value="left" ${el.alignment === 'left' ? 'selected' : ''}>Left</option>
                        <option value="center" ${el.alignment === 'center' ? 'selected' : ''}>Center</option>
                        <option value="right" ${el.alignment === 'right' ? 'selected' : ''}>Right</option>
                    </select>
                </div>
            </div>
            <div class="prop-row">
                <div class="prop-field">
                    <label>Text Color</label>
                    <input type="color" value="${(el.color || '#000000').substring(0,7)}" oninput="updateElProp('color', this.value)">
                </div>
                <div class="prop-field">
                    <label>Bold</label>
                    <select onchange="updateElProp('bold', this.value === 'true')">
                        <option value="false" ${!el.bold ? 'selected' : ''}>Normal</option>
                        <option value="true" ${el.bold ? 'selected' : ''}>Bold</option>
                    </select>
                </div>
            </div>
        `;
    }

    if (el.type === "card") {
        html += `
            <div class="prop-row">
                <div class="prop-field">
                    <label>BG Color</label>
                    <input type="color" value="${(el.backgroundColor || '#FFFFFF').substring(0,7)}" oninput="updateElProp('backgroundColor', this.value)">
                </div>
                <div class="prop-field">
                    <label>Border</label>
                    <input type="color" value="${(el.borderColor || '#FFB347').substring(0,7)}" oninput="updateElProp('borderColor', this.value)">
                </div>
            </div>
        `;
    }

    if (el.type === "shape") {
        html += `
            <div class="prop-field">
                <label>BG Color</label>
                <input type="color" value="${(el.backgroundColor || '#FFB347').substring(0,7)}" oninput="updateElProp('backgroundColor', this.value)">
            </div>
        `;
    }

    html += `<button class="btn-delete" onclick="deleteElement()">🗑️ Delete Element</button>`;

    content.innerHTML = html;
}

function updateElProp(prop, value) {
    const slide = currentSlide();
    const el = slide.elements.find(e => e.id === selectedElementId);
    if (!el) return;
    el[prop] = value;
    renderCanvas();
    updateElementOnServer(el);
}

// ============ BACKGROUND COLORS ============

function renderBgColors() {
    const grid = document.getElementById("bg-colors");
    grid.innerHTML = "";
    BG_COLORS.forEach(color => {
        const swatch = document.createElement("div");
        swatch.className = "color-swatch";
        swatch.style.backgroundColor = color;
        swatch.onclick = () => changeBgColor(color);
        grid.appendChild(swatch);
    });

    const custom = document.getElementById("bg-custom");
    custom.value = currentSlide().background || "#FFFFFF";
    custom.oninput = () => changeBgColor(custom.value);
}

function changeBgColor(color) {
    const slide = currentSlide();
    slide.background = color;
    renderCanvas();
    fetch(`/api/slides/${slide.id}/background`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ background: color })
    });
}

// ============ ADD ELEMENTS ============

async function addTextElement() {
    const slide = currentSlide();
    const resp = await fetch(`/api/slides/${slide.id}/elements`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            type: "text",
            content: "New Text",
            x: 20, y: 40, width: 60, height: 12,
            fontSize: 24, color: "#2C1804", bold: false, alignment: "center",
            fontFamily: "Open Sans"
        })
    });
    const data = await resp.json();
    if (data.element) {
        slide.elements.push(data.element);
        selectedElementId = data.element.id;
        renderCanvas();
        renderProperties();
        showToast("Text added!");
    }
}

async function addCardElement() {
    const slide = currentSlide();
    const resp = await fetch(`/api/slides/${slide.id}/elements`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            type: "card",
            content: "New Card",
            x: 20, y: 30, width: 60, height: 30,
            fontSize: 16, color: "#2C1804", bold: false, alignment: "center",
            backgroundColor: "#FFFFFF", borderColor: "#FFB347"
        })
    });
    const data = await resp.json();
    if (data.element) {
        slide.elements.push(data.element);
        selectedElementId = data.element.id;
        renderCanvas();
        renderProperties();
        showToast("Card added!");
    }
}

// ============ DELETE ELEMENT ============

async function deleteElement() {
    if (!selectedElementId) return;
    const slide = currentSlide();
    await fetch(`/api/slides/${slide.id}/elements/${selectedElementId}`, { method: "DELETE" });
    slide.elements = slide.elements.filter(e => e.id !== selectedElementId);
    selectedElementId = null;
    renderCanvas();
    renderProperties();
    showToast("Element deleted");
}

// ============ SERVER SYNC ============

async function updateElementOnServer(el) {
    const slide = currentSlide();
    await fetch(`/api/slides/${slide.id}/elements/${el.id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(el)
    });
}

async function saveAllSlides() {
    await fetch("/api/slides", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(slides)
    });
}

// ============ UNDO / REDO ============

async function doUndo() {
    const resp = await fetch("/api/undo", { method: "POST" });
    const data = await resp.json();
    if (data.status === "ok") {
        const r = await fetch("/api/slides");
        slides = await r.json();
        renderSlideList();
        renderCanvas();
        renderProperties();
        showToast("Undo");
    } else {
        showToast("Nothing to undo");
    }
}

async function doRedo() {
    const resp = await fetch("/api/redo", { method: "POST" });
    const data = await resp.json();
    if (data.status === "ok") {
        const r = await fetch("/api/slides");
        slides = await r.json();
        renderSlideList();
        renderCanvas();
        renderProperties();
        showToast("Redo");
    } else {
        showToast("Nothing to redo");
    }
}

// ============ IMPORT / EXPORT ============

function exportJSON() {
    const blob = new Blob([JSON.stringify(slides, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "lion_king_presentation.json";
    a.click();
    URL.revokeObjectURL(url);
    showToast("JSON exported!");
}

function importJSON() {
    document.getElementById("jsonFileInput").click();
}

async function handleJSONImport(event) {
    const file = event.target.files[0];
    if (!file) return;
    const text = await file.text();
    try {
        const data = JSON.parse(text);
        if (!Array.isArray(data)) throw new Error("Expected array");
        const resp = await fetch("/api/import/json", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });
        if (resp.ok) {
            slides = data;
            currentSlideIndex = 0;
            selectedElementId = null;
            renderSlideList();
            renderCanvas();
            renderProperties();
            showToast("JSON imported!");
        }
    } catch (e) {
        showToast("Invalid JSON file");
    }
    event.target.value = "";
}

async function exportPPTX() {
    showToast("Generating PPTX...");
    try {
        const resp = await fetch("/api/export/pptx", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(slides)
        });
        if (resp.ok) {
            const blob = await resp.blob();
            const url = URL.createObjectURL(blob);
            const a = document.createElement("a");
            a.href = url;
            a.download = "lion_king_presentation.pptx";
            a.click();
            URL.revokeObjectURL(url);
            showToast("PPTX downloaded!");
        } else {
            showToast("Error generating PPTX");
        }
    } catch (e) {
        showToast("Error: " + e.message);
    }
}

// ============ KEYBOARD ============

function setupKeyboard() {
    document.addEventListener("keydown", (e) => {
        if (e.ctrlKey && e.key === "z") {
            e.preventDefault();
            doUndo();
        } else if (e.ctrlKey && e.key === "y") {
            e.preventDefault();
            doRedo();
        } else if (e.key === "Delete" && selectedElementId) {
            const ae = document.activeElement;
            if (ae && (ae.contentEditable === "true" || ae.tagName === "INPUT" || ae.tagName === "TEXTAREA")) return;
            deleteElement();
        } else if (e.key === "Escape") {
            deselectAll();
        }
    });
}

// ============ TOAST ============

function showToast(msg) {
    const toast = document.getElementById("toast");
    toast.textContent = msg;
    toast.classList.remove("hidden");
    clearTimeout(toast._timeout);
    toast._timeout = setTimeout(() => {
        toast.classList.add("hidden");
    }, 2000);
}

// Canvas click deselect
document.addEventListener("DOMContentLoaded", () => {
    const canvas = document.getElementById("slide-canvas");
    canvas.addEventListener("click", (e) => {
        if (e.target === canvas) {
            deselectAll();
        }
    });
});

// ============ INIT ============

init();
