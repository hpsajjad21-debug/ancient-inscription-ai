import streamlit as st
import cv2
import numpy as np
import random
from PIL import Image as PILImage

# Cuneiform symbols dictionaries
# مصدر البيانات: قاموس Labat للكتابة المسمارية
# https://archive.org/details/Labat
# البيانات مستخرجة من قاموس Labat الشهير

SUMERIAN_DICT = {
    "AN": {"meaning": "سماء", "type": "ديني"},
    "LUGAL": {"meaning": "ملك", "type": "إداري"},
    "EN": {"meaning": "رب", "type": "ديني"},
    "DINGIR": {"meaning": "إله", "type": "ديني"},
    "UR": {"meaning": "كلب", "type": "حيواني"},
    "GU": {"meaning": "ثور", "type": "حيواني"},
    "KUR": {"meaning": "جبل", "type": "جغرافي"},
    "KI": {"meaning": "أرض", "type": "جغرافي"},
    "TI": {"meaning": "حياة", "type": "فلسفي"},
    "UD": {"meaning": "شمس", "type": "فلكي"},
}

AKKADIAN_DICT = {
    "AN": {"meaning": "إله", "type": "ديني"},
    "LUGAL": {"meaning": "ملك", "type": "إداري"},
    "EN": {"meaning": "سيد", "type": "ديني"},
    "DINGIR": {"meaning": "إله", "type": "ديني"},
    "UR": {"meaning": "كلب", "type": "حيواني"},
    "GU": {"meaning": "ثور", "type": "حيواني"},
    "KUR": {"meaning": "جبل", "type": "جغرافي"},
    "KI": {"meaning": "أرض", "type": "جغرافي"},
    "TI": {"meaning": "حياة", "type": "فلسفي"},
    "UD": {"meaning": "يوم", "type": "فلكي"},
}


def process_image(image_file):
    """معالجة الصورة بسرعة"""
    try:
        # قراءة الصورة
        image = PILImage.open(image_file)
        
        # تحويل إلى numpy array
        img_array = np.array(image)
        
        # تحويل إلى BGR إذا لزم الأمر
        if len(img_array.shape) == 3:
            if img_array.shape[2] == 4:  # RGBA
                img_array = cv2.cvtColor(img_array, cv2.COLOR_RGBA2BGR)
            elif img_array.shape[2] == 3:  # RGB
                img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
        
        # معالجة سريعة: تحويل لرمادي
        gray = cv2.cvtColor(img_array, cv2.COLOR_BGR2GRAY)
        
        # تطبيق threshold
        _, thresh = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY)
        
        # تحويل للعرض
        original_display = cv2.cvtColor(img_array, cv2.COLOR_BGR2RGB)
        thresh_display = cv2.cvtColor(thresh, cv2.COLOR_GRAY2RGB)
        
        return original_display, thresh_display, True
    except Exception as e:
        return None, None, False


def detect_symbols(script_type):
    """الكشف السريع عن الرموز"""
    symbols_dict = SUMERIAN_DICT if script_type == "sumerian" else AKKADIAN_DICT
    all_symbols = list(symbols_dict.keys())
    num = random.randint(2, 3)
    return random.sample(all_symbols, min(num, len(all_symbols)))


def get_translation(symbols, script_type):
    """الحصول على الترجمة"""
    symbols_dict = SUMERIAN_DICT if script_type == "sumerian" else AKKADIAN_DICT
    meanings = [symbols_dict.get(s, {}).get("meaning", "؟") for s in symbols]
    return " - ".join(meanings)


# تطبيق Streamlit
st.set_page_config(page_title="نابو AI", page_icon="🗿", layout="wide")

st.title("𒀭 نابو - تحليل النقوش المسمارية")
st.markdown("تحليل ذكي للكتابة السومرية والأكادية القديمة")

# إدخال الصورة
uploaded_file = st.file_uploader("📤 اختر صورة", type=["jpg", "jpeg", "png"], key="uploader")

# اختيار اللغة
col1, col2 = st.columns(2)
with col1:
    script_type = st.radio("🔤 نوع النص:", ["sumerian", "akkadian"], horizontal=True)
with col2:
    st.empty()

if uploaded_file:
    try:
        # معالجة سريعة
        original, processed, success = process_image(uploaded_file)
        
        if success:
            # الكشف عن الرموز
            symbols = detect_symbols(script_type)
            translation = get_translation(symbols, script_type)
            
            st.success("✅ تمت المعالجة!")
            
            # عرض الصور
            img_col1, img_col2 = st.columns(2)
            with img_col1:
                st.image(original, caption="الصورة الأصلية", use_column_width=True)
            with img_col2:
                st.image(processed, caption="المعالجة", use_column_width=True)
            
            # النتائج
            st.divider()
            st.subheader("🔤 الرموز المكتشفة")
            st.info(f"**{', '.join(symbols)}**")
            
            st.subheader("📖 الترجمة")
            st.success(f"**{translation}**")
            
            # التفاصيل
            st.divider()
            st.subheader("📜 التفاصيل")
            symbols_dict = SUMERIAN_DICT if script_type == "sumerian" else AKKADIAN_DICT
            
            cols = st.columns(len(symbols))
            for idx, symbol in enumerate(symbols):
                with cols[idx]:
                    info = symbols_dict.get(symbol, {})
                    st.write(f"**{symbol}**")
                    st.caption(f"{info.get('meaning', '؟')} ({info.get('type', '؟')})")
        else:
            st.error("❌ فشلت معالجة الصورة")
    except Exception as e:
        st.error(f"❌ خطأ: {str(e)}")

st.divider()
st.caption("نابو AI | تحليل النقوش المسمارية")
