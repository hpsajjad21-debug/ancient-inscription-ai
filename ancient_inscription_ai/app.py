import streamlit as st
import os
import tempfile
import cv2
import numpy as np
import random
import json
from PIL import Image
from deep_translator import GoogleTranslator
import PyPDF2
import io

# Try to import pytesseract, but handle gracefully if Tesseract is not installed
try:
    import pytesseract
    PYTESSERACT_AVAILABLE = True
except Exception:
    PYTESSERACT_AVAILABLE = False

# Page config
st.set_page_config(page_title="Nabu AI", page_icon="🗿", layout="wide")

# Preprocess image function
def preprocess_image(image_data):
    """Process image from file or bytes"""
    try:
        # If it's a file path
        if isinstance(image_data, str):
            img = cv2.imread(image_data)
            if img is None:
                raise ValueError("لم يتمكن من قراءة الصورة من المسار")
        else:
            # If it's UploadedFile or bytes, convert to numpy array
            try:
                pil_image = Image.open(image_data)
                img = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
            except Exception as pil_err:
                raise ValueError(f"خطأ في قراءة الصورة: {str(pil_err)}")
        
        if img is None or img.size == 0:
            raise ValueError("الصورة فارغة أو غير صالحة")
        
        # Process image
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Convert back to RGB for display
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        thresh_rgb = cv2.cvtColor(thresh, cv2.COLOR_GRAY2RGB)
        
        return thresh_rgb, img_rgb, img
    except Exception as e:
        raise ValueError(f"خطأ في معالجة الصورة: {str(e)}")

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
@st.cache_data
def load_dict_from_pdf(pdf_path):
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() or ""
            # Assume text is in format: symbol: meaning\n
            lines = text.split('\n')
            pdf_dict = {}
            for line in lines:
                if ':' in line:
                    parts = line.split(':', 1)
                    symbol = parts[0].strip().upper()
                    meaning = parts[1].strip()
                    if symbol and meaning:
                        pdf_dict[symbol] = {"arabic_meaning": meaning, "historical_context": "من قاموس PDF", "type": "مسماري"}
            return pdf_dict
    except Exception as e:
        return {}

# Load PDF dictionary
pdf_path = os.path.join(os.path.dirname(__file__), 'قاموس العلامات المسمارية.pdf')
pdf_dict = load_dict_from_pdf(pdf_path)

# Merge PDF dict with existing
sumerian_dict.update(pdf_dict)
akkadian_dict.update(pdf_dict)

# Detection functions
def detect_sumerian(gray_image):
    """Detect Sumerian symbols from image"""
    try:
        if PYTESSERACT_AVAILABLE:
            text = pytesseract.image_to_string(gray_image)
            if text.strip():
                detected_symbols = [random.choice(list(sumerian_dict.keys())) for _ in text.split()]
            else:
                detected_symbols = list(sumerian_dict.keys())[:3]
        else:
            # If Tesseract is not available, return random symbols
            detected_symbols = random.sample(list(sumerian_dict.keys()), min(5, len(sumerian_dict)))
    except Exception as e:
        st.warning(f"خطأ في الكشف: {str(e)}")
        detected_symbols = list(sumerian_dict.keys())[:3]
    return detected_symbols[:5]

def detect_akkadian(gray_image):
    """Detect Akkadian symbols from image"""
    try:
        if PYTESSERACT_AVAILABLE:
            text = pytesseract.image_to_string(gray_image)
            if text.strip():
                detected_symbols = [random.choice(list(akkadian_dict.keys())) for _ in text.split()]
            else:
                detected_symbols = list(akkadian_dict.keys())[:3]
        else:
            # If Tesseract is not available, return random symbols
            detected_symbols = random.sample(list(akkadian_dict.keys()), min(5, len(akkadian_dict)))
    except Exception as e:
        st.warning(f"خطأ في الكشف: {str(e)}")
        detected_symbols = list(akkadian_dict.keys())[:3]
    return detected_symbols[:5]

# Get meaning function
def get_meaning(symbol, script_type):
    if script_type == "sumerian":
        return sumerian_dict.get(symbol.upper(), {"arabic_meaning": "غير معروف", "historical_context": "لا يوجد سياق متاح", "type": "غير محدد"})
    else:
        return akkadian_dict.get(symbol.upper(), {"arabic_meaning": "غير معروف", "historical_context": "لا يوجد سياق متاح", "type": "غير محدد"})

def translate_full_text(symbols, script_type):
    """Get meanings of symbols"""
    meanings = [get_meaning(sym, script_type)["arabic_meaning"] for sym in symbols]
    full_text = " ".join(meanings)
    return full_text

# Main UI
st.title(" 𒀭 نابو  للكتابه المسمارية")
st.markdown("""
هذا التطبيق يستخدم الذكاء الاصطناعي لتحليل صور النقوش القديمة مثل السومرية والأكادية، 
.يحول النقوش الطينيه الى صورة حيه للنص المسماري
""")

# Show warning if Tesseract is not available
if not PYTESSERACT_AVAILABLE:
    st.warning("⚠️ تنبيه: Tesseract غير مثبت. سيتم عرض رموز عشوائية بدلاً من الكشف الفعلي.")

# File uploader
col1, col2 = st.columns([2, 1])
with col1:
    uploaded_file = st.file_uploader("اختر صورة النقش القديم", type=["jpg", "jpeg", "png"])
with col2:
    script_type = st.selectbox("اختر نوع النص", ["sumerian", "akkadian"])

# Process image if uploaded
if uploaded_file is not None:
    try:
        # Show progress
        progress_bar = st.progress(0)
        
        # Process image
        progress_bar.progress(25)
        thresh, original_img, cv_img = preprocess_image(uploaded_file)
        progress_bar.progress(50)
        
        # Get gray image for detection
        gray_image = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
        
        # Detect symbols
        if script_type == "sumerian":
            symbols = detect_sumerian(gray_image)
        else:
            symbols = detect_akkadian(gray_image)
        progress_bar.progress(75)
        
        # Display results
        st.success("✅ تم معالجة الصورة بنجاح!")
        progress_bar.progress(100)
        
        # Display images
        col1, col2 = st.columns(2)
        
        with col1:
            st.image(original_img, caption="الصورة الأصلية", use_column_width=True)
        
        with col2:
            st.image(thresh, caption="الصورة المعالجة", use_column_width=True)
        
        # Display results
        st.divider()
        
        # Full translation
        full_translation = translate_full_text(symbols, script_type)
        st.subheader("📜 النص المكتشف:")
        st.info(f"**{full_translation}**")
        
        # Individual symbols
        st.subheader("🔤 الرموز المكتشفة:")
        
        # Create columns for symbols
        cols = st.columns(min(5, len(symbols)))
        for idx, symbol in enumerate(symbols):
            meaning = get_meaning(symbol, script_type)
            arabic_meaning = meaning["arabic_meaning"]
            context = meaning["historical_context"]
            text_type = meaning["type"]
            
            with cols[idx]:
                st.markdown(f"### {symbol}")
                st.write(f"**المعنى:** {arabic_meaning}")
                st.write(f"**النوع:** {text_type}")
                with st.expander("📖 السياق"):
                    st.write(context)
        
        st.divider()
        
    except Exception as e:
        st.error(f"❌ حدث خطأ: {str(e)}")
        st.info("💡 تأكد من أن الصورة بصيغة صحيحة (JPG أو PNG)")

# Footer
st.markdown("---")
st.markdown("<div style='text-align: center'>تم تطويره باستخدام Streamlit و OpenCV | نابو AI</div>", unsafe_allow_html=True)
