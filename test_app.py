#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
اختبار سريع للتطبيق - التحقق من الوظائف الأساسية
"""

import sys
sys.path.insert(0, '/workspaces/ancient-inscription-ai')

from ancient_inscription_ai.app import (
    sumerian_dict, akkadian_dict, extended_dict,
    detect_sumerian, detect_akkadian, get_meaning, translate_full_text
)

def test_dictionaries():
    """اختبار القواموس"""
    print("🔍 اختبار القواموس...")
    assert len(sumerian_dict) > 0, "القاموس السومري فارغ!"
    assert len(akkadian_dict) > 0, "القاموس الأكادي فارغ!"
    assert len(extended_dict) > 0, "القاموس الموسع فارغ!"
    print(f"✅ السومري: {len(sumerian_dict)} رموز")
    print(f"✅ الأكادي: {len(akkadian_dict)} رموز")
    print(f"✅ الموسع: {len(extended_dict)} رموز")

def test_detection():
    """اختبار الكشف عن الرموز"""
    print("\n🔍 اختبار الكشف...")
    sumerian = detect_sumerian("")
    akkadian = detect_akkadian("")
    print(f"✅ تم الكشف عن {len(sumerian)} رموز سومرية: {sumerian}")
    print(f"✅ تم الكشف عن {len(akkadian)} رموز أكادية: {akkadian}")

def test_meaning_lookup():
    """اختبار البحث عن المعاني"""
    print("\n🔍 اختبار البحث عن المعاني...")
    meaning = get_meaning("AN", "sumerian")
    assert "arabic_meaning" in meaning, "لا يوجد معنى!"
    print(f"✅ AN (السومري): {meaning['arabic_meaning']}")
    
    meaning = get_meaning("KUR", "akkadian")
    assert "arabic_meaning" in meaning, "لا يوجد معنى!"
    print(f"✅ KUR (الأكادي): {meaning['arabic_meaning']}")

def test_translation():
    """اختبار الترجمة"""
    print("\n🔍 اختبار الترجمة...")
    symbols = ["AN", "LUGAL"]
    translation = translate_full_text(symbols, "sumerian")
    print(f"✅ ترجمة {symbols}: {translation}")
    
    symbols = ["KUR", "KI"]
    translation = translate_full_text(symbols, "akkadian")
    print(f"✅ ترجمة {symbols}: {translation}")

if __name__ == "__main__":
    print("=" * 50)
    print("🚀 اختبار نابو AI - تحليل الكتابة المسمارية")
    print("=" * 50)
    
    try:
        test_dictionaries()
        test_detection()
        test_meaning_lookup()
        test_translation()
        
        print("\n" + "=" * 50)
        print("✅ جميع الاختبارات نجحت!")
        print("=" * 50)
    except Exception as e:
        print(f"\n❌ خطأ: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
