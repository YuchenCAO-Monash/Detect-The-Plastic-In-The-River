document.addEventListener('DOMContentLoaded', () => {


    const uploadArea = document.getElementById('upload-area');
    const fileInput = document.getElementById('file-input');
    const resultArea = document.getElementById('result-area');
    const resultImage = document.getElementById('result-image');
    const spinner = document.getElementById('loading-spinner');

    function generateUUID() {
        return crypto.randomUUID ? crypto.randomUUID() : 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function(c) {
            var r = Math.random() * 16 | 0, v = c == 'x' ? r : (r & 0x3 | 0x8);
            return v.toString(16);
        });
    }

    uploadArea.addEventListener('click', () => fileInput.click());
    uploadArea.addEventListener('dragover', (e) => { e.preventDefault(); uploadArea.style.borderColor = '#0066cc'; });
    uploadArea.addEventListener('dragleave', () => { uploadArea.style.borderColor = '#d2d2d7'; });
    uploadArea.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadArea.style.borderColor = '#d2d2d7';
        if (e.dataTransfer.files.length) handleFile(e.dataTransfer.files[0]);
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length) handleFile(e.target.files[0]);
    });

    function handleFile(file) {
        if (!file.type.startsWith('image/')) { alert('Please upload an image file.'); return; }
        const reader = new FileReader();
        reader.onload = async (e) => {
            const base64Image = e.target.result.split(',')[1];
            uploadArea.style.display = 'none';
            resultArea.style.display = 'flex';
            resultImage.style.display = 'none';
            spinner.style.display = 'block';
            await sendInferenceRequest(base64Image);
        };
        reader.readAsDataURL(file);
    }

    async function sendInferenceRequest(base64Image) {
        const payload = { uuid: generateUUID(), image: base64Image };

        try {
            // 使用相对路径！完美避开 CORS 报错，且 K8s 部署免修改
            const [predictRes, annotateRes] = await Promise.all([
                fetch(`/api/predict`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                }),
                fetch(`/api/annotate`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                })
            ]);

            if (!predictRes.ok || !annotateRes.ok) throw new Error('API Request Failed');

            const predictData = await predictRes.json();
            const annotateData = await annotateRes.json();

            // 1. 渲染标注后的图像 (来自 annotate 接口)
            if (annotateData.annotated_image) {
                 resultImage.src = `data:image/jpeg;base64,${annotateData.annotated_image}`;
                 resultImage.style.display = 'block';
            }

            // 2. 渲染数量和速度指标 (来自 predict 接口)
            document.getElementById('val-count').innerText = predictData.count || 0;
            document.getElementById('val-pre').innerText = `${predictData.speed_preprocess_ms ? predictData.speed_preprocess_ms.toFixed(1) : 0} ms`;
            document.getElementById('val-inf').innerText = `${predictData.speed_inference_ms ? predictData.speed_inference_ms.toFixed(1) : 0} ms`;
            document.getElementById('val-post').innerText = `${predictData.speed_postprocess_ms ? predictData.speed_postprocess_ms.toFixed(1) : 0} ms`;

        } catch (error) {
            console.error('Inference Error:', error);
            alert('Failed to connect to backend. Please check console (F12).');
            uploadArea.style.display = 'block';
            resultArea.style.display = 'none';
        } finally {
            spinner.style.display = 'none';
        }
    }
});