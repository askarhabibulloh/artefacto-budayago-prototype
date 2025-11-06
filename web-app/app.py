import os
import json
import numpy as np
import tensorflow as tf
from flask import Flask, request, render_template_string, url_for
from PIL import Image as PILImage

app = Flask(__name__)

# Load model
MODEL_PATH = "model/ArteFacto_model.keras"
try:
    model = tf.keras.models.load_model(MODEL_PATH)
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

# Load data artefak dari JSON
with open('data-artefak.json', 'r', encoding='utf-8') as f:
    data_artefak = json.load(f)

# Class labels sesuai dengan model yang ditraining
classes = [
    "arca_agastya", "arca_brahma", "arca_candra", "arca_durga", "arca_ganesha",
    "arca_gupolo","jaladwara", "arca_nandhi","panel_relief", "arca_siwa", "arca_surya", "arca_wisnu"
]

def preprocess_image(image):
    """Preprocess image untuk prediksi model"""
    image = image.resize((224, 224))
    image = np.array(image) / 255.0
    image = np.expand_dims(image, axis=0)
    return image

def get_artifact_info(class_name):
    """Ambil informasi artefak dari data JSON"""
    return data_artefak.get("data_artefak", {}).get(class_name, None)

def get_image_filename(class_name):
    """Generate nama file gambar berdasarkan class name"""
    # Mapping class name ke nama file gambar
    image_mapping = {
        "arca_agastya": "agastya Small.png",
        "arca_brahma": "brahma Small.png", 
        "arca_candra": "candra Small.png",
        "arca_durga": "durga Small.png",
        "arca_ganesha": "ganesa Small.png",
        "arca_gupolo": "gupolo Small.png",
        "arca_nandhi": "nandhi Small.png",
        "arca_siwa": "siwa Small.png",
        "arca_surya": "surya Small.png",
        "arca_wisnu": "wisnu Small.png",
        "jaladwara": "jaladwara Small.png",
        "panel_relief": "panel-relief Small.png"
    }
    return image_mapping.get(class_name, "default.png")

# HTML Templates
index_html = """
<!DOCTYPE html>
<html>
<head>
    <title>ArteFacto - Klasifikasi Artefak Candi Prambanan</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" type="text/css" href="/static/styles4.css">
    <link rel="icon" href="/static/favicon.png" type="image/png">
</head>
<body>
    <div class="container">
        <h1>ArteFacto</h1>
        <p class="description">
            Aplikasi klasifikasi artefak Candi Prambanan menggunakan teknologi AI. 
            Ambil foto artefak untuk mendapatkan informasi lengkap tentang sejarah dan fungsinya.
        </p>
        
        <div class="upload-section">
            <button id="cameraBtn" class="btn-primary">📷 Gunakan Kamera</button>
            <button id="uploadBtn" class="btn-secondary">📁 Upload Gambar</button>
        </div>
        
        <div id="cameraSection" class="camera-section" style="display:none;">
            <select id="cameraSelect" class="camera-select"></select>
            <video id="video" autoplay playsinline></video>
            <button id="capture" class="btn-capture">📸 Ambil Foto</button>
        </div>
        
        <form id="uploadForm" action="/predict" method="post" enctype="multipart/form-data" style="display:none;">
            <input type="file" name="file" id="fileInput" accept="image/*" class="file-input">
            <button type="submit" class="btn-analyze">🔍 Analisis Artefak</button>
        </form>
        
        <canvas id="canvas" style="display:none;"></canvas>
    </div>

    <script>
        let stream = null;
        const video = document.getElementById('video');
        const cameraBtn = document.getElementById('cameraBtn');
        const uploadBtn = document.getElementById('uploadBtn');
        const cameraSection = document.getElementById('cameraSection');
        const uploadForm = document.getElementById('uploadForm');
        const fileInput = document.getElementById('fileInput');
        const cameraSelect = document.getElementById('cameraSelect');
        const captureBtn = document.getElementById('capture');
        const canvas = document.getElementById('canvas');

        // Camera button handler
        cameraBtn.addEventListener('click', async () => {
            if (cameraSection.style.display === 'none') {
                try {
                    await initCamera();
                    cameraSection.style.display = 'block';
                    uploadForm.style.display = 'none';
                } catch (err) {
                    console.error('Camera access failed:', err);
                }
            } else {
                stopCamera();
                cameraSection.style.display = 'none';
            }
        });

        // Upload button handler
        uploadBtn.addEventListener('click', () => {
            stopCamera();
            cameraSection.style.display = 'none';
            uploadForm.style.display = 'block';
        });

        // Initialize camera
        async function initCamera() {
            try {
                stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' } });
                video.srcObject = stream;
                
                const devices = await navigator.mediaDevices.enumerateDevices();
                cameraSelect.innerHTML = '';
                
                devices.forEach(device => {
                    if (device.kind === 'videoinput') {
                        const option = document.createElement('option');
                        option.value = device.deviceId;
                        option.text = device.label || `Camera ${cameraSelect.length + 1}`;
                        cameraSelect.appendChild(option);
                    }
                });
            } catch (err) {
                console.error('Camera initialization failed:', err);
                throw err;
            }
        }

        // Stop camera
        function stopCamera() {
            if (stream) {
                stream.getTracks().forEach(track => track.stop());
                stream = null;
            }
        }

        // Camera select change
        cameraSelect.addEventListener('change', async () => {
            if (stream) {
                stopCamera();
                try {
                    stream = await navigator.mediaDevices.getUserMedia({ 
                        video: { deviceId: { exact: cameraSelect.value } } 
                    });
                    video.srcObject = stream;
                } catch (err) {
                    console.error('Camera switch failed:', err);
                }
            }
        });

        // Capture photo
        captureBtn.addEventListener('click', () => {
            const context = canvas.getContext('2d');
            canvas.width = video.videoWidth;
            canvas.height = video.videoHeight;
            context.drawImage(video, 0, 0, canvas.width, canvas.height);
            
            canvas.toBlob(blob => {
                const file = new File([blob], "capture.jpg", { type: "image/jpeg" });
                const dataTransfer = new DataTransfer();
                dataTransfer.items.add(file);
                fileInput.files = dataTransfer.files;
                uploadForm.style.display = 'block';
            }, 'image/jpeg');
        });
    </script>
</body>
</html>
"""

result_html = """
<!DOCTYPE html>
<html>
<head>
    <title>Hasil Klasifikasi - ArteFacto</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="stylesheet" type="text/css" href="/static/styles4.css">
    <link rel="stylesheet" type="text/css" href="/static/result-styles.css">
    <link rel="icon" href="/static/favicon.png" type="image/png">
</head>
<body>
    <div class="container">
        <h1>Informasi Artefak</h1>
        
        {% if prediction %}
            <div class="result-card">
                <img src="{{ image_url }}" alt="{{ prediction }}" class="artifact-image">
                <h2 class="artifact-name">{{ prediction.replace('_', ' ').title() }}</h2>
                <script>console.log('Confidence: {{ confidence }}%');</script>
                
                {% if artifact %}
                    <div class="artifact-details">
                        {% if artifact.deskripsi and artifact.deskripsi.umum %}
                            <div class="info-section">
                                <h3>Deskripsi</h3>
                                <p>{{ artifact.deskripsi.umum }}</p>
                            </div>
                        {% endif %}
                        
                        {% if artifact.fungsi %}
                            <div class="info-section">
                                <h3>Fungsi</h3>
                                {% for key, value in artifact.fungsi.items() %}
                                    <div class="function-item">
                                        <strong>{{ key.replace('_', ' ').title() }}:</strong>
                                        <p>{{ value }}</p>
                                    </div>
                                {% endfor %}
                            </div>
                        {% endif %}
                    </div>
                {% else %}
                    <p class="no-info">Informasi detail tidak tersedia.</p>
                {% endif %}
            </div>
        {% else %}
            <div class="error-card">
                <p>❌ {{ error }}</p>
            </div>
        {% endif %}
        
        <button onclick="window.location.href='/'" class="btn-back"> Analisis Lagi</button>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(index_html)

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return render_template_string(result_html, error="Tidak ada file yang diupload!")

    file = request.files['file']
    if file.filename == '':
        return render_template_string(result_html, error="Tidak ada file yang dipilih!")

    try:
        # Preprocess image
        img = PILImage.open(file.stream).convert("RGB")
        processed_image = preprocess_image(img)

        # Prediksi
        if model is None:
            return render_template_string(result_html, error="Model tidak dapat dimuat!")
            
        prediction = model.predict(processed_image, verbose=0)[0]
        prediction_index = np.argmax(prediction)
        confidence = float(prediction[prediction_index]) * 100

        if 0 <= prediction_index < len(classes):
            predicted_class = classes[prediction_index]
            
            # Get artifact info
            artifact = get_artifact_info(predicted_class)
            
            # Get image URL
            image_filename = get_image_filename(predicted_class)
            image_url = url_for('static', filename=f'images/{image_filename}')

            return render_template_string(
                result_html,
                prediction=predicted_class,
                confidence=f"{confidence:.1f}",
                image_url=image_url,
                artifact=artifact
            )
        else:
            return render_template_string(result_html, error="Indeks prediksi di luar jangkauan!")

    except Exception as e:
        return render_template_string(result_html, error=f"Error: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)