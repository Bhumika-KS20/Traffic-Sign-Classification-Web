/**
 * TrafficVision AI — Traffic Sign Classification Front-End Application
 */

document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('fileInput');
    const dropzoneContent = document.getElementById('dropzoneContent');
    const previewWrapper = document.getElementById('previewWrapper');
    const imagePreview = document.getElementById('imagePreview');
    const btnClear = document.getElementById('btnClear');
    const btnClassify = document.getElementById('btnClassify');
    const btnSpinner = document.getElementById('btnSpinner');
    const scanline = document.getElementById('scanline');
    
    // Preview metadata
    const metaFileName = document.getElementById('metaFileName');
    const metaFileDim = document.getElementById('metaFileDim');

    // Result card states
    const idleState = document.getElementById('idleState');
    const processingState = document.getElementById('processingState');
    const activeResults = document.getElementById('activeResults');

    // Result fields
    const resName = document.getElementById('resName');
    const resCategory = document.getElementById('resCategory');
    const resLatency = document.getElementById('resLatency');
    const resConfFill = document.getElementById('resConfFill');
    const resConfText = document.getElementById('resConfText');
    const resDescription = document.getElementById('resDescription');
    const resAdvice = document.getElementById('resAdvice');
    const probList = document.getElementById('probList');

    // Comparison images
    const compOriginalImg = document.getElementById('compOriginalImg');
    const compPreprocessedImg = document.getElementById('compPreprocessedImg');

    // Navigation & Catalog
    const statusText = document.getElementById('statusText');
    const catalogGrid = document.getElementById('catalogGrid');
    const catalogFilter = document.getElementById('catalogFilter');

    // State Variables
    let selectedFile = null;
    let base64Image = null;

    // GTSRB Class Catalogue Data (43 Classes)
    const GTSRB_CLASSES = [
        { id: 0, name: "Speed limit (20km/h)", cat: "Speed Limit" },
        { id: 1, name: "Speed limit (30km/h)", cat: "Speed Limit" },
        { id: 2, name: "Speed limit (50km/h)", cat: "Speed Limit" },
        { id: 3, name: "Speed limit (60km/h)", cat: "Speed Limit" },
        { id: 4, name: "Speed limit (70km/h)", cat: "Speed Limit" },
        { id: 5, name: "Speed limit (80km/h)", cat: "Speed Limit" },
        { id: 6, name: "End of speed limit (80km/h)", cat: "End of Restriction" },
        { id: 7, name: "Speed limit (100km/h)", cat: "Speed Limit" },
        { id: 8, name: "Speed limit (120km/h)", cat: "Speed Limit" },
        { id: 9, name: "No passing", cat: "Prohibitory" },
        { id: 10, name: "No passing for trucks >3.5t", cat: "Prohibitory" },
        { id: 11, name: "Right-of-way at intersection", cat: "Priority" },
        { id: 12, name: "Priority road", cat: "Priority" },
        { id: 13, name: "Yield", cat: "Priority" },
        { id: 14, name: "Stop", cat: "Prohibitory" },
        { id: 15, name: "No vehicles", cat: "Prohibitory" },
        { id: 16, name: "Vehicles >3.5t prohibited", cat: "Prohibitory" },
        { id: 17, name: "No entry", cat: "Prohibitory" },
        { id: 18, name: "General caution", cat: "Warning" },
        { id: 19, name: "Dangerous curve left", cat: "Warning" },
        { id: 20, name: "Dangerous curve right", cat: "Warning" },
        { id: 21, name: "Double curve", cat: "Warning" },
        { id: 22, name: "Bumpy road", cat: "Warning" },
        { id: 23, name: "Slippery road", cat: "Warning" },
        { id: 24, name: "Road narrows right", cat: "Warning" },
        { id: 25, name: "Road work", cat: "Warning" },
        { id: 26, name: "Traffic signals", cat: "Warning" },
        { id: 27, name: "Pedestrians", cat: "Warning" },
        { id: 28, name: "Children crossing", cat: "Warning" },
        { id: 29, name: "Bicycles crossing", cat: "Warning" },
        { id: 30, name: "Beware of ice/snow", cat: "Warning" },
        { id: 31, name: "Wild animals crossing", cat: "Warning" },
        { id: 32, name: "End speed & passing limits", cat: "End of Restriction" },
        { id: 33, name: "Turn right ahead", cat: "Mandatory" },
        { id: 34, name: "Turn left ahead", cat: "Mandatory" },
        { id: 35, name: "Ahead only", cat: "Mandatory" },
        { id: 36, name: "Go straight or right", cat: "Mandatory" },
        { id: 37, name: "Go straight or left", cat: "Mandatory" },
        { id: 38, name: "Keep right", cat: "Mandatory" },
        { id: 39, name: "Keep left", cat: "Mandatory" },
        { id: 40, name: "Roundabout mandatory", cat: "Mandatory" },
        { id: 41, name: "End of no passing", cat: "End of Restriction" },
        { id: 42, name: "End no passing trucks", cat: "End of Restriction" }
    ];

    // Initialize Application
    initApp();

    function initApp() {
        checkBackendHealth();
        renderCatalog('all');
        setupEventListeners();
    }

    // Ping API Health Check
    async function checkBackendHealth() {
        try {
            const res = await fetch('/api/health');
            const data = await res.json();
            if (data.status === 'online' && data.model_loaded) {
                statusText.textContent = 'API & Model Online';
            } else {
                statusText.textContent = 'API Offline';
            }
        } catch (e) {
            console.warn('Backend API connection error:', e);
            statusText.textContent = 'Standalone Mode';
        }
    }

    // Render GTSRB Class Catalog Chips
    function renderCatalog(filterCategory) {
        if (!catalogGrid) return;
        catalogGrid.innerHTML = '';

        const filtered = filterCategory === 'all' 
            ? GTSRB_CLASSES 
            : GTSRB_CLASSES.filter(c => c.cat === filterCategory || (filterCategory === 'Prohibitory' && c.cat === 'Speed Limit'));

        filtered.forEach(c => {
            const chip = document.createElement('div');
            chip.className = 'class-chip';
            chip.innerHTML = `
                <span class="chip-id">#${c.id.toString().padStart(2, '0')}</span>
                <span class="chip-name">${c.name}</span>
            `;
            catalogGrid.appendChild(chip);
        });
    }

    // Setup Event Handlers
    function setupEventListeners() {
        // Catalog filter buttons
        if (catalogFilter) {
            catalogFilter.addEventListener('click', (e) => {
                if (e.target.classList.contains('filter-btn')) {
                    document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
                    e.target.classList.add('active');
                    const filter = e.target.getAttribute('data-filter');
                    renderCatalog(filter);
                }
            });
        }

        // File input change
        fileInput.addEventListener('change', (e) => {
            if (e.target.files && e.target.files[0]) {
                handleFileSelect(e.target.files[0]);
            }
        });

        // Drag & Drop
        ['dragenter', 'dragover'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                dropzone.classList.add('dragover');
            }, false);
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                dropzone.classList.remove('dragover');
            }, false);
        });

        dropzone.addEventListener('drop', (e) => {
            const dt = e.dataTransfer;
            const files = dt.files;
            if (files && files[0]) {
                handleFileSelect(files[0]);
            }
        });

        // Clear image button
        btnClear.addEventListener('click', (e) => {
            e.stopPropagation();
            resetUploadState();
        });

        // Classify Action Button
        btnClassify.addEventListener('click', () => {
            if (selectedFile || base64Image) {
                runClassification();
            }
        });
    }

    // Process Selected File
    function handleFileSelect(file) {
        if (!file.type.startsWith('image/')) {
            alert('Please select a valid image file (JPG, PNG, WEBP).');
            return;
        }

        selectedFile = file;
        const reader = new FileReader();

        reader.onload = (e) => {
            base64Image = e.target.result;
            imagePreview.src = base64Image;
            compOriginalImg.src = base64Image;

            // Load natural dimensions
            const imgTemp = new Image();
            imgTemp.onload = () => {
                metaFileDim.textContent = `${imgTemp.naturalWidth} × ${imgTemp.naturalHeight} px`;
            };
            imgTemp.src = base64Image;

            metaFileName.textContent = file.name.length > 20 ? file.name.substring(0, 18) + '...' : file.name;

            // Show preview UI
            dropzoneContent.classList.add('hidden');
            previewWrapper.classList.remove('hidden');
            btnClassify.disabled = false;
        };

        reader.readAsDataURL(file);
    }

    // Reset Upload State
    function resetUploadState() {
        selectedFile = null;
        base64Image = null;
        fileInput.value = '';
        imagePreview.src = '';
        compOriginalImg.src = '';
        
        previewWrapper.classList.add('hidden');
        dropzoneContent.classList.remove('hidden');
        btnClassify.disabled = true;

        // Reset Results Card
        activeResults.classList.add('hidden');
        processingState.classList.add('hidden');
        idleState.classList.remove('hidden');
    }

    // Execute Model Classification API
    async function runClassification() {
        if (!selectedFile && !base64Image) return;

        // Set Loading UI State
        btnClassify.disabled = true;
        btnSpinner.classList.remove('hidden');
        scanline.classList.add('active');

        idleState.classList.add('hidden');
        activeResults.classList.add('hidden');
        processingState.classList.remove('hidden');

        try {
            let response;
            if (selectedFile) {
                const formData = new FormData();
                formData.append('image', selectedFile);

                response = await fetch('/api/classify', {
                    method: 'POST',
                    body: formData
                });
            } else {
                response = await fetch('/api/classify', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ image: base64Image })
                });
            }

            const data = await response.json();

            if (data.success) {
                renderResults(data);
            } else {
                alert('Classification error: ' + (data.error || 'Unknown error'));
                processingState.classList.add('hidden');
                idleState.classList.remove('hidden');
            }

        } catch (error) {
            console.error('Classification error:', error);
            alert('Failed to connect to ML backend server. Ensure python app.py is running.');
            processingState.classList.add('hidden');
            idleState.classList.remove('hidden');
        } finally {
            btnClassify.disabled = false;
            btnSpinner.classList.add('hidden');
            scanline.classList.remove('active');
        }
    }

    // Render Classification Results
    function renderResults(data) {
        processingState.classList.add('hidden');
        activeResults.classList.remove('hidden');

        resName.textContent = data.name;
        resCategory.textContent = data.category;
        resCategory.style.backgroundColor = data.color || '#ef4444';
        resLatency.innerHTML = `<i class="fa-solid fa-bolt"></i> ${data.latency_ms}ms`;

        // Animate confidence bar
        const confidencePct = data.confidence.toFixed(1);
        resConfText.textContent = `${confidencePct}%`;
        setTimeout(() => {
            resConfFill.style.width = `${confidencePct}%`;
        }, 100);

        resDescription.textContent = data.description;
        resAdvice.textContent = data.advice;

        // Render Preprocessed Thumbnail
        if (data.preprocessed_thumbnail) {
            compPreprocessedImg.src = data.preprocessed_thumbnail;
        }

        // Render Top 5 Probabilities
        probList.innerHTML = '';
        if (data.top_5 && data.top_5.length > 0) {
            data.top_5.forEach((item, index) => {
                const row = document.createElement('div');
                row.className = 'prob-row';
                const pct = item.confidence.toFixed(1);
                const color = index === 0 ? (data.color || '#ef4444') : '#94a3b8';

                row.innerHTML = `
                    <div class="prob-name" title="${item.name}">${item.name}</div>
                    <div class="prob-track">
                        <div class="prob-bar" style="width: 0%; background-color: ${color};"></div>
                    </div>
                    <div class="prob-percent">${pct}%</div>
                `;
                probList.appendChild(row);

                // Animate probability bar widths
                setTimeout(() => {
                    row.querySelector('.prob-bar').style.width = `${pct}%`;
                }, 150 + (index * 80));
            });
        }
    }
});
