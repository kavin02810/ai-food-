document.addEventListener('DOMContentLoaded', () => {
    // Navbar active state
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-links a');
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // Upload functionality
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const imagePreview = document.getElementById('image-preview');
    const analyzeBtn = document.getElementById('analyze-btn');
    const uploadForm = document.getElementById('upload-form');
    const loading = document.getElementById('loading');

    if (dropZone && fileInput) {
        dropZone.addEventListener('click', () => fileInput.click());

        dropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropZone.style.borderColor = 'var(--red-primary)';
            dropZone.style.background = 'rgba(230, 57, 70, 0.1)';
        });

        dropZone.addEventListener('dragleave', (e) => {
            e.preventDefault();
            dropZone.style.borderColor = 'var(--glass-border)';
            dropZone.style.background = 'transparent';
        });

        dropZone.addEventListener('drop', (e) => {
            e.preventDefault();
            dropZone.style.borderColor = 'var(--glass-border)';
            dropZone.style.background = 'transparent';
            if (e.dataTransfer.files.length) {
                fileInput.files = e.dataTransfer.files;
                showPreview();
            }
        });

        fileInput.addEventListener('change', showPreview);

        function showPreview() {
            if (fileInput.files && fileInput.files[0]) {
                const reader = new FileReader();
                reader.onload = (e) => {
                    imagePreview.src = e.target.result;
                    imagePreview.style.display = 'block';
                    dropZone.style.display = 'none';
                    analyzeBtn.disabled = false;
                }
                reader.readAsDataURL(fileInput.files[0]);
            }
        }
    }

    if (uploadForm) {
        uploadForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            analyzeBtn.style.display = 'none';
            loading.style.display = 'block';

            const formData = new FormData(uploadForm);
            try {
                const response = await fetch('/upload', {
                    method: 'POST',
                    body: formData
                });
                const data = await response.json();
                
                // Store data in sessionStorage to pass to prediction page
                sessionStorage.setItem('predictionData', JSON.stringify(data));
                window.location.href = '/prediction';
            } catch (error) {
                console.error('Error:', error);
                alert('An error occurred during analysis.');
                analyzeBtn.style.display = 'block';
                loading.style.display = 'none';
            }
        });
    }

    // Prediction page logic
    const predictionPage = document.getElementById('prediction-container');
    if (predictionPage) {
        const dataStr = sessionStorage.getItem('predictionData');
        if (dataStr) {
            const data = JSON.parse(dataStr);
            document.getElementById('pred-image').src = data.image_url;
            document.getElementById('pred-class').textContent = data.food_class;
            document.getElementById('pred-conf').textContent = data.confidence;
            
            const n = data.nutrition;
            document.getElementById('nutr-cal').textContent = n.Calories;
            document.getElementById('nutr-pro').textContent = n.Protein;
            document.getElementById('nutr-carb').textContent = n.Carbs;
            document.getElementById('nutr-fat').textContent = n.Fat;
            document.getElementById('nutr-fib').textContent = n.Fiber;
        } else {
            predictionPage.innerHTML = '<p>No recent prediction found. Please <a href="/upload" style="color:var(--red-primary);">upload an image</a> first.</p>';
        }
    }
});
