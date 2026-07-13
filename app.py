from flask import Flask, render_template, request, jsonify
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os
import threading
import gradio as gr

# Mempertahankan inisialisasi aplikasi Flask milikmu
app = Flask(__name__)

# Memuat model Xception yang sedang dilatih
MODEL_PATH = 'model_xception_wajah.h5'

# Variabel model global, akan dimuat saat request pertama agar tidak berat di awal
model = None

# URUTAN KELAS (Pastikan urutan ini sama persis dengan hasil print di Cell 2 Notebook Anda!)
classes = ['jijik', 'marah', 'sedih', 'senang', 'takut']

app.config['UPLOAD_FOLDER'] = 'static'

def get_model():
    global model
    if model is None:
        if os.path.exists(MODEL_PATH):
            model = tf.keras.models.load_model(MODEL_PATH)
        else:
            raise FileNotFoundError(f"File model '{MODEL_PATH}' belum ditemukan. Pastikan training di notebook sudah selesai!")
    return model

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'Tidak ada file yang diunggah'})
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'Nama file kosong'})
    
    if file:
        # Simpan file gambar yang diunggah sementara ke folder static
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(file_path)
        
        try:
            # Pemuatan model AI
            current_model = get_model()
            
            # Preprocessing gambar standar arsitektur Xception (299x299 piksel)
            img = image.load_img(file_path, target_size=(299, 299))
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)
            img_array = tf.keras.applications.xception.preprocess_input(img_array)
            
            # Proses Prediksi oleh AI
            predictions = current_model.predict(img_array)
            highest_score_index = np.argmax(predictions)
            result_emotion = classes[highest_score_index]
            confidence = float(predictions[0][highest_score_index] * 100)
            
            return jsonify({
                'prediksi': result_emotion.upper(),
                'akurasi_prediksi': f"{confidence:.2f}%",
                'gambar_url': file_path
            })
        except Exception as e:
            return jsonify({'error': str(e)})

# ===================================================================
# JEMBATAN OTOMATIS UNTUK HUGGING FACE SPACES (GRADIO BLANK TEMPLATE)
# ===================================================================

# Fungsi untuk menjalankan server Flask di background thread pada port internal lokal (5000)
def run_flask():
    app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False)

# Memulai background thread Flask sebelum Gradio diluncurkan
threading.Thread(target=run_flask, daemon=True).start()

# Menampilkan antarmuka HTML Flask kamu di dalam frame utama Hugging Face
with gr.Blocks(title="Sistem Deteksi Ekspresi Wajah") as demo:
    gr.HTML(
        """
        <iframe src="http://127.0.0.1:5000" width="100%" height="950px" style="border:none;"></iframe>
        """
    )

if __name__ == '__main__':
    # Hugging Face Spaces secara default akan membuka port wajib 7860 untuk menampilkan visual web
    demo.launch(server_name='0.0.0.0', server_port=7860)