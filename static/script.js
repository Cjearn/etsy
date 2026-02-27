document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('dropZone');
    const fileInput = document.getElementById('fileInput');
    const fileList = document.getElementById('fileList');
    const form = document.getElementById('uploadForm');
    const submitBtn = document.getElementById('submitBtn');
    const btnText = submitBtn.querySelector('.btn-text');
    const loader = submitBtn.querySelector('.loader');
    const resultSection = document.getElementById('resultSection');
    const resultMessages = document.getElementById('resultMessages');
    const downloadBtn = document.getElementById('downloadBtn');
    const resetBtn = document.getElementById('resetBtn');

    // Drag and drop handling
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => dropZone.classList.add('dragover'), false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => dropZone.classList.remove('dragover'), false);
    });

    dropZone.addEventListener('drop', handleDrop, false);

    function handleDrop(e) {
        const dt = e.dataTransfer;
        const files = dt.files;
        fileInput.files = files; // Assign files to input
        updateFileList(files);
    }

    fileInput.addEventListener('change', function() {
        updateFileList(this.files);
    });

    function updateFileList(files) {
        fileList.innerHTML = '';
        if (files.length > 0) {
            const count = Math.min(files.length, 3);
            for(let i=0; i<count; i++) {
                const badge = document.createElement('span');
                badge.className = 'file-badge';
                badge.innerText = files[i].name;
                fileList.appendChild(badge);
            }
            if(files.length > 3) {
                const badge = document.createElement('span');
                badge.className = 'file-badge';
                badge.innerText = `+${files.length - 3} more`;
                fileList.appendChild(badge);
            }
        }
    }

    // Form submission
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(form);

        // Validation
        const images = formData.getAll('images');
        if (images.length === 0 || images[0].name === '') {
            alert('Please select at least one image.');
            return;
        }

        const keywordsFile = formData.get('keywordsFile');
        const manualKeywords = formData.get('manualKeywords');
        
        if ((!keywordsFile || keywordsFile.name === '') && !manualKeywords.trim()) {
            alert('Please provide keywords either via file or manual entry.');
            return;
        }

        // UI Loading State
        btnText.classList.add('hidden');
        loader.classList.remove('hidden');
        submitBtn.disabled = true;

        try {
            const response = await fetch('/upload', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();

            if (response.ok) {
                // Formatting results
                resultMessages.innerHTML = data.details.map(msg => `<div>${msg}</div>`).join('');
                downloadBtn.href = data.download_url;
                
                // Switch Views
                form.classList.add('hidden');
                resultSection.classList.remove('hidden');
            } else {
                alert('Error: ' + (data.error || 'Unknown error occurred'));
            }

        } catch (error) {
            alert('Connection error. Is the server running?');
            console.error('Error:', error);
        } finally {
            // Reset UI
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
            submitBtn.disabled = false;
        }
    });

    // Reset Flow
    resetBtn.addEventListener('click', () => {
        form.reset();
        fileList.innerHTML = '';
        resultSection.classList.add('hidden');
        form.classList.remove('hidden');
    });
});
