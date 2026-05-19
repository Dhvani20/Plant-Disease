// Document Ready
document.addEventListener('DOMContentLoaded', () => {

    // --- UPLOAD & PREVIEW LOGIC ---
    const fileInput = document.getElementById('file-input');
    const previewContainer = document.getElementById('preview-container');
    const dropZone = document.getElementById('drop-zone');
    const submitBtn = document.getElementById('submit-btn');

    if (fileInput) {
        fileInput.addEventListener('change', handleFileSelect);
    }

    if (dropZone) {
        dropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropZone.classList.add('dragover');
        });
        dropZone.addEventListener('dragleave', () => dropZone.classList.remove('dragover'));
        dropZone.addEventListener('drop', (e) => {
            e.preventDefault();
            dropZone.classList.remove('dragover');
            fileInput.files = e.dataTransfer.files;
            handleFileSelect();
        });
    }

    function handleFileSelect() {
        const files = fileInput.files;
        previewContainer.innerHTML = '';
        
        if (files.length > 0) {
            previewContainer.classList.remove('d-none');
            submitBtn.disabled = false;
            
            Array.from(files).forEach((file, index) => {
                const reader = new FileReader();
                reader.onload = (e) => {
                    const div = document.createElement('div');
                    div.className = 'col-md-3 preview-item';
                    div.innerHTML = `
                        <img src="${e.target.result}" class="preview-img shadow-sm">
                        <div class="remove-preview" onclick="removeFile(${index})">&times;</div>
                    `;
                    previewContainer.appendChild(div);
                };
                reader.readAsDataURL(file);
            });
        } else {
            previewContainer.classList.add('d-none');
            submitBtn.disabled = true;
        }
    }

    // --- CAMERA LOGIC ---
    const cameraBtn = document.getElementById('camera-btn');
    const cameraModal = new bootstrap.Modal(document.getElementById('cameraModal'));
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const captureBtn = document.getElementById('capture-btn');
    let stream = null;

    if (cameraBtn) {
        cameraBtn.addEventListener('click', async () => {
            try {
                stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' } });
                video.srcObject = stream;
                cameraModal.show();
            } catch (err) {
                alert('Camera access denied or not available.');
            }
        });
    }

    if (captureBtn) {
        captureBtn.addEventListener('click', () => {
            const context = canvas.getContext('2d');
            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;
            context.drawImage(video, 0, 0, canvas.width, canvas.height);
            
            canvas.toBlob((blob) => {
                const file = new File([blob], "camera_capture.jpg", { type: "image/jpeg" });
                const dataTransfer = new DataTransfer();
                dataTransfer.items.add(file);
                fileInput.files = dataTransfer.files;
                handleFileSelect();
                
                // Stop camera and close modal
                stream.getTracks().forEach(track => track.stop());
                cameraModal.hide();
            }, 'image/jpeg');
        });
    }

    // --- SPINNER ON SUBMIT ---
    const uploadForm = document.getElementById('upload-form');
    if (uploadForm) {
        uploadForm.addEventListener('submit', () => {
            const btn = document.getElementById('submit-btn');
            if (btn) {
                btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span> Processing...';
                btn.disabled = true;
            }
        });
    }
});

function removeFile(index) {
    const fileInput = document.getElementById('file-input');
    fileInput.value = '';
    const container = document.getElementById('preview-container');
    if (container) {
        container.innerHTML = '';
        container.classList.add('d-none');
    }
    const btn = document.getElementById('submit-btn');
    if (btn) btn.disabled = true;
}
