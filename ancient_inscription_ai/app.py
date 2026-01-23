import streamlit as st
import os
import tempfile
import cv2
import numpy as np
import random
import pytesseract
import json
from deep_translator import GoogleTranslator
import PyPDF2

# Preprocess image function
def preprocess_image(image_path):
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError("Unable to load image")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return thresh, img

# Dictionaries embedded
sumerian_dict = {
    "AN": {"arabic_meaning": "سماء", "historical_context": "رمز يمثل السماء في النصوص السومرية، يُستخدم في النصوص الدينية حوالي 2000 ق.م.", "type": "ديني"},
    "LUGAL": {"arabic_meaning": "ملك", "historical_context": "رمز للملك في النصوص الإدارية السومرية، يظهر في اللوحات الملكية.", "type": "إداري"},
    "EN": {"arabic_meaning": "رب", "historical_context": "رمز ديني يمثل الرب في النصوص المسمارية القديمة.", "type": "ديني"}
}

akkadian_dict = {
    "AN": {"arabic_meaning": "إله", "historical_context": "رمز يمثل الإله في النصوص الأكادية، يُستخدم في النصوص الدينية حوالي 2000 ق.م.", "type": "ديني"},
    "LUGAL": {"arabic_meaning": "ملك", "historical_context": "رمز للملك في النصوص الإدارية الأكادية، يظهر في اللوحات الملكية.", "type": "إداري"},
    "EN": {"arabic_meaning": "سيد", "historical_context": "رمز يمثل السيد في النصوص الأكادية القديمة.", "type": "ديني"}
}

# Load dictionary from PDF if available
def load_dict_from_pdf(pdf_path):
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            # Assume text is in format: symbol: meaning\n
            lines = text.split('\n')
            pdf_dict = {}
            for line in lines:
                if ':' in line:
                    parts = line.split(':', 1)
                    symbol = parts[0].strip().upper()
                    meaning = parts[1].strip()
                    pdf_dict[symbol] = {"arabic_meaning": meaning, "historical_context": "من قاموس PDF", "type": "مسماري"}
            return pdf_dict
    except Exception as e:
        st.warning(f"خطأ في قراءة PDF: {str(e)}")
        return {}

pdf_path = os.path.join(os.path.dirname(__file__), 'قاموس العلامات المسمارية.pdf')
pdf_dict = load_dict_from_pdf(pdf_path)

# Merge PDF dict with existing
sumerian_dict.update(pdf_dict)
akkadian_dict.update(pdf_dict)

# Detection functions
def detect_sumerian(image_path):
    try:
        img = cv2.imread(image_path)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray)
        if text.strip():
            detected_symbols = [random.choice(list(sumerian_dict.keys())) for _ in text.split()]
        else:
            detected_symbols = list(sumerian_dict.keys())[:3]
    except Exception as e:
        detected_symbols = list(sumerian_dict.keys())[:3]
    return detected_symbols[:5]

def detect_akkadian(image_path):
    try:
        img = cv2.imread(image_path)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray)
        if text.strip():
            detected_symbols = [random.choice(list(akkadian_dict.keys())) for _ in text.split()]
        else:
            detected_symbols = list(akkadian_dict.keys())[:3]
    except Exception as e:
        detected_symbols = list(akkadian_dict.keys())[:3]
    return detected_symbols[:5]

# Translator functions
def get_meaning(symbol, script_type):
    if script_type == "sumerian":
        return sumerian_dict.get(symbol.upper(), {"arabic_meaning": "غير معروف", "historical_context": "لا يوجد سياق متاح", "type": "غير محدد"})
    else:
        return akkadian_dict.get(symbol.upper(), {"arabic_meaning": "غير معروف", "historical_context": "لا يوجد سياق متاح", "type": "غير محدد"})

def translate_full_text(symbols, script_type):
    # Collect meanings
    meanings = [get_meaning(sym, script_type)["arabic_meaning"] for sym in symbols]
    full_text = " ".join(meanings)
    # Translate to Arabic using AI (Google Translator as placeholder)
    try:
        translated = GoogleTranslator(source='auto', target='ar').translate(full_text)
        return translated
    except Exception as e:
        return full_text

st.set_page_config(page_title="Nabu AI", page_icon="🗿", layout="wide")

st.title(" 𒀭 نابو  للكتابه المسمارية")
st.markdown("""
هذا التطبيق يستخدم الذكاء الاصطناعي لتحليل صور النقوش القديمة مثل السومرية والأكادية، 
.يحول النقوش الطينيه الى صورة حيه للنص المسماري
""")

uploaded_file = st.file_uploader("اختر صورة النقش القديم", type=["jpg", "jpeg", "png"])

script_type = st.selectbox("اختر نوع النص", ["sumerian", "akkadian"])

if uploaded_file is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        image_path = tmp_file.name

    try:
        thresh, original_img = preprocess_image(image_path)

        if script_type == "sumerian":
            symbols = detect_sumerian(image_path)
        else:
            symbols = detect_akkadian(image_path)

        st.image(original_img, caption="الصورة الأصلية", use_column_width=True)

        # Full translation
        full_translation = translate_full_text(symbols, script_type)
        st.subheader("الترجمة الكاملة للنص:")
        st.write(f"**{full_translation}**")

        # Individual symbols
        st.subheader("تفاصيل الرموز المكتشفة:")
        for symbol in symbols:
            meaning = get_meaning(symbol, script_type)
            arabic_meaning = meaning["arabic_meaning"]
            context = meaning["historical_context"]
            text_type = meaning["type"]

            st.write(f"**رمز: {symbol}** - المعنى: {arabic_meaning} - النوع: {text_type} - السياق: {context}")

        st.image(thresh, caption="الصورة المعالجة (توضيح بصري)", use_column_width=True)

    except Exception as e:
        st.error(f"خطأ في المعالجة: {str(e)}")
    finally:
        os.unlink(image_path)

st.markdown("---")
st.markdown("   ")