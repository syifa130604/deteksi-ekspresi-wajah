import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image

# 1. Load model Xception kamu
model = tf.keras.models.load_model("model_xception_wajah.h5", compile=False)

# 2. Sesuaikan dengan label kelas ekspresi di project-mu (contoh urutan umum)
# Silakan urutkan sesuai dengan urutan kelas saat kamu training data kemarin
class_names = ['jijik', 'marah', 'sedih', 'senang', 'takut'] 

def predict_expression(img):
    if img is None:
        return "Silakan masukkan gambar terlebih dahulu."
    
    # Preprocessing gambar agar sesuai input model Xception (biasanya 299x299 atau 224x224)
    # Sesuaikan ukuran target_size di bawah ini dengan input modelmu kemarin!
    img = img.resize((299, 299)) 
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array = tf.expand_dims(img_array, 0)  # Membuat batch axis
    img_array = img_array / 255.0  # Normalisasi jika saat training menggunakan ini

    # Prediksi
    predictions = model.predict(img_array)
    score = tf.nn.softmax(predictions[0])
    
    # Mengembalikan hasil dalam bentuk kamus/dictionary untuk Gradio Label
    return {class_names[i]: float(score[i]) for i in range(len(class_names))}

# 3. Buat Antarmuka Gradio yang Keren
demo = gr.Interface(
    fn=predict_expression,
    inputs=gr.Image(type="pil", label="Unggah Foto Wajah"),
    outputs=gr.Label(num_top_classes=3, label="Hasil Prediksi Ekspresi"),
    title="Deteksi Ekspresi Wajah - Xception Model",
    description="Unggah foto wajah untuk memprediksi ekspresi emosi (Marah, Jijik, Sedih, Senang, Takut)."
)

# Launch aplikasi (Hugging Face akan otomatis mendeteksi port-nya jika pakai demo.launch)
if __name__ == "__main__":
    demo.launch()