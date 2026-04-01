from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from fastapi.responses import FileResponse
import tensorflow as tf
import numpy as np
from PIL import Image
import io
from gtts import gTTS
import uuid

from pydantic import BaseModel

class TTSRequest(BaseModel):
    text: str

app = FastAPI()

# =========================
# CORS
# =========================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# MODEL PATH (LOCAL ONLY)
# =========================
MODEL_PATH = "trained_model.keras"
model = tf.keras.models.load_model(MODEL_PATH)

# =========================
# CLASS LABELS
# =========================
class_name = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
    'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew',
    'Cherry_(including_sour)___healthy',
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
    'Corn_(maize)___Common_rust_', 'Corn_(maize)___Northern_Leaf_Blight',
    'Corn_(maize)___healthy', 'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy', 'Orange___Haunglongbing_(Citrus_greening)',
    'Peach___Bacterial_spot', 'Peach___healthy',
    'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy',
    'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
    'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch', 'Strawberry___healthy',
    'Tomato___Bacterial_spot', 'Tomato___Early_blight',
    'Tomato___Late_blight', 'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]
disease_info = {
  "Apple___Apple_scab":
    "مرض كيبان فشكل بقع خضرا وكحلة فالوراق ديال التفاح وكيأثر حتى على الثمرة",

  "Apple___Black_rot":
    "كيخلي التفاح يولي فيه بقع كحلين وكيخسر الثمرة",

  "Apple___Cedar_apple_rust":
    "بقع صفرا وبرتقالية كيبانو فالوراق وكيضعفو النبتة",

  "Apple___healthy":
    "شجرة التفاح باينة مزيانة وما فيها حتى مشكل",

  "Blueberry___healthy":
    "نبتة التوت الأزرق مزيانة وما فيها حتى مرض",

  "Cherry_(including_sour)___Powdery_mildew":
    "طبقة بيضا كيبان بحال الدقيق فوق الوراق ديال الكرز",

  "Cherry_(including_sour)___healthy":
    "شجرة الكرز باينة مزيانة",

  "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot":
    "بقع رمادية طويلة كيبانو فالوراق ديال الذرة",

  "Corn_(maize)___Common_rust_":
    "نقط صغار لونهم برتقالي ولا بني فالوراق",

  "Corn_(maize)___Northern_Leaf_Blight":
    "بقع كبار وطوال فالوراق وكيخليهم ينشفو",

  "Corn_(maize)___healthy":
    "الذرة باينة بصحة جيدة",

  "Grape___Black_rot":
    "كيخلي العنب ينشف ويولي لونو كحل",

  "Grape___Esca_(Black_Measles)":
    "مرض كيخلي الوراق يتلون وكيأثر على العنب",

  "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)":
    "بقع كحلين فالوراق ديال العنب",

  "Grape___healthy":
    "العنب باين مزيان وما فيه حتى مشكل",

  "Orange___Haunglongbing_(Citrus_greening)":
    "مرض خطير كيخلي الوراق يصفر والثمرة كتبقى صغيرة وما كتبنش مزيان",

  "Peach___Bacterial_spot":
    "بقع صغار وكحلين فالوراق والثمرة ديال الخوخ",

  "Peach___healthy":
    "الخوخ باين مزيان",

  "Pepper,_bell___Bacterial_spot":
    "بقع كحلين وصغار فالوراق ديال الفلفلة",

  "Pepper,_bell___healthy":
    "الفلفلة باينة بصحة جيدة",

  "Potato___Early_blight":
    "بقع بنية دائرية فالوراق ديال البطاطا",

  "Potato___Late_blight":
    "مرض خطير كيخلي الوراق ييبسو بسرعة وكيخسر المحصول",

  "Potato___healthy":
    "البطاطا باينة مزيانة",

  "Raspberry___healthy":
    "التوت الأحمر باين بصحة جيدة",

  "Soybean___healthy":
    "الصوجا باينة مزيانة",

  "Squash___Powdery_mildew":
    "طبقة بيضا بحال الغبرة فوق الوراق",

  "Strawberry___Leaf_scorch":
    "كيخلي الوراق ديال الفريز يتحرقو من الجوانب",

  "Strawberry___healthy":
    "الفريز باين مزيان",

  "Tomato___Bacterial_spot":
    "بقع صغار وكحلين فالوراق ديال الطماطم",

  "Tomato___Early_blight":
    "بقع بنية كيبانو فالوراق وكيكبروا مع الوقت",

  "Tomato___Late_blight":
    "مرض خطير كيخلي الوراق يولي فيهم بقع كحلين وكينتاشر بسرعة",

  "Tomato___Leaf_Mold":
    "طبقة خضرا ولا صفرا كيبان تحت الوراق",

  "Tomato___Septoria_leaf_spot":
    "بقع صغار بزاف كيبانو فالوراق",

  "Tomato___Spider_mites Two-spotted_spider_mite":
    "حشرات صغار كيديرو خيوط وكيضرو الوراق",

  "Tomato___Target_Spot":
    "بقع دائرية كبار فالوراق",

  "Tomato___Tomato_Yellow_Leaf_Curl_Virus":
    "كيخلي الوراق يصفرو ويتلوّاو",

  "Tomato___Tomato_mosaic_virus":
    "كيبدل لون الوراق وكيولي فيه خلط ديال الألوان",

  "Tomato___healthy":
    "الطماطم باينة مزيانة وما فيها حتى مشكل"
};

# =========================
# IMAGE PREPROCESSING
# =========================
def preprocess_image(image_bytes):
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    image = image.resize((128, 128))

    img_array = np.array(image) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    return img_array

# =========================
# ROUTES
# =========================
@app.get("/")
def home():
    return {"message": "Plant Disease API running 🚀"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        image_bytes = await file.read()

        input_data = preprocess_image(image_bytes)

        predictions = model.predict(input_data)
        result_index = int(np.argmax(predictions))
        disease = class_name[result_index]
        return {
            "success": True,
            "prediction_index": result_index,
            "disease": disease,
            "explanation": disease_info.get(disease, "No explanation available for this disease.")
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
    
@app.post("/speak")
async def speak(text: str):
    try:
        filename = f"voice_{uuid.uuid4()}.mp3"

        tts = gTTS(text=text, lang="ar")  # Arabic voice
        tts.save(filename)

        return FileResponse(filename, media_type="audio/mpeg", filename=filename)

    except Exception as e:
        return {"error": str(e)}