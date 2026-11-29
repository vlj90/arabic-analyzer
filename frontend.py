import json  # مكتبة لتحويل التقرير إلى صيغة JSON

import pandas as pd  # مكتبة لتنظيم البيانات وعرضها في جداول
import requests  # مكتبة إرسال الطلبات للـ API
import streamlit as st  # مكتبة بناء الواجهة

# إعدادات الصفحة
st.set_page_config(page_title="Arabic Text Analyzer", page_icon="📊", layout="wide")

# عنوان المشروع
st.title("Arabic Text Analyzer")

# وصف المشروع
st.write("Upload a CSV file to analyze Arabic text.")

# رابط الـ API الخاص بتحليل النصوص
API_URL = "http://127.0.0.1:8000/analyze"

# إضافة خاصية رفع ملفات CSV
uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

# التحقق من رفع الملف
if uploaded_file is not None:
    st.success("File uploaded successfully!")

    # إضافة زر تحليل الملف
    if st.button("Analyze Text"):
        # تجهيز الملف لإرساله إلى الـ API
        files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "text/csv")}

        # محاولة الاتصال بالسيرفر ومعالجة الأخطاء
        try:
            # إرسال الملف إلى الـ Backend
            response = requests.post(API_URL, files=files, timeout=60)

            # التحقق من نجاح عملية التحليل
            if response.status_code == 200:
                st.success("Analysis completed successfully!")

                # عرض نتيجة التحليل
                # تخزين نتائج التحليل
                report = response.json()

                # عرض عنوان النتائج
                st.subheader("Analysis Results")

                # عرض إجمالي عدد الكلمات
                st.metric("Total Words", report["total_words"])

                # تحويل الكلمات وتكرارها إلى جدول
                df = pd.DataFrame(report["top_20_words"], columns=["Word", "Frequency"])

                # عرض الرسم البياني
                st.subheader("Most Frequent Words")

                # عرض الرسم البياني بشكل أفقي ومرتب حسب التكرار
                st.bar_chart(
                    df, x="Word", y="Frequency", horizontal=True, sort="-Frequency"
                )

                # عرض جدول الكلمات
                st.subheader("Word Frequency Table")

                # إخفاء أرقام الصفوف من الجدول
                st.dataframe(df, hide_index=True)

                # تحويل التقرير إلى صيغة JSON مع الحفاظ على اللغة العربية
                json_report = json.dumps(report, ensure_ascii=False, indent=4)

                # إضافة زر لتحميل التقرير
                st.download_button(
                    label="Download JSON Report",
                    data=json_report.encode("utf-8"),
                    file_name="report.json",
                    mime="application/json",
                    on_click="ignore",
                )

            else:
                # عرض رسالة الخطأ
                try:
                    st.error(response.json().get("detail", "Analysis failed."))
                except ValueError:
                    st.error(f"Server error: {response.status_code}")

        # معالجة خطأ تجاوز مهلة الانتظار
        except requests.exceptions.Timeout:
            st.error("Request timed out. Please try again.")

        # معالجة خطأ عدم الاتصال بالسيرفر
        except requests.exceptions.ConnectionError:
            st.error(
                "Unable to connect to the server. Please make sure FastAPI is running."
            )

        # معالجة الأخطاء الأخرى المتعلقة بالطلب
        except requests.exceptions.RequestException:
            st.error("An unexpected request error occurred.")
