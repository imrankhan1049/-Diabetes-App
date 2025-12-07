import streamlit as st
import pickle
import numpy as np
import time
import os

# ১. পেজ কনফিগারেশন
st.set_page_config(
    page_title="HealthGuard Pro",
    page_icon="🏥",
    layout="wide"
)

# ২. কাস্টম CSS (কালার ফিক্স - লেখা কালো করা হয়েছে)
st.markdown("""
    <style>
    /* ১. ব্যাকগ্রাউন্ড এবং টেক্সট কালার ফিক্স */
    .stApp {
        background: linear-gradient(to bottom right, #E0F7FA, #E8F5E9);
        color: #000000 !important; /* সব লেখা কালো হবে */
    }
    
    /* যেকোনো লেখা (Paragraph, Header) কালো হবে */
    p, h1, h2, h3, h4, h5, h6, span, div, label {
        color: #004D40 !important; /* ডিপ টিল কালার */
    }
    
    /* ২. ইনপুট কার্ড ডিজাইন */
    .input-container {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        border-top: 5px solid #00897B;
    }

    /* ৩. ইনপুট বক্সের ভেতরের লেখা কালো করা (গুরুত্বপূর্ণ) */
    .stNumberInput input {
        color: black !important;
    }

    /* ৪. বাটন ডিজাইন */
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #00897B, #4DB6AC);
        color: white !important; /* বাটনের লেখা সাদা */
        border: none;
        padding: 12px 24px;
        font-size: 20px;
        font-weight: bold;
        border-radius: 50px;
        cursor: pointer;
        transition: all 0.3s ease;
        margin-top: 20px;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        background: linear-gradient(90deg, #00695C, #00897B);
        box-shadow: 0 6px 15px rgba(0, 105, 92, 0.4);
    }
    
    /* ৫. রেজাল্ট বক্স */
    .result-box {
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin-top: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# ৩. ফাইল লোড
try:
    if os.path.exists('diabetes_model.sav') and os.path.exists('scaler.sav'):
        model = pickle.load(open('diabetes_model.sav', 'rb'))
        scaler = pickle.load(open('scaler.sav', 'rb'))
    else:
        st.error("⚠️ সিস্টেম ফাইল মিসিং! দয়া করে diabetes_model.sav এবং scaler.sav চেক করুন।")
        st.stop()
except:
    st.error("⚠️ লোডিং এরর!")
    st.stop()

# ৪. সাইডবার
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3004/3004458.png", width=120)
    st.title("HealthGuard Pro")
    st.markdown("---")
    st.info("💡 **টিপস:** ল্যাব রিপোর্টের মান ইংরেজিতে লিখুন।")

# ৫. মেইন হেডার
col_h1, col_h2 = st.columns([1, 5])
with col_h1:
    st.image("https://media.tenor.com/2s_0d6GgWdAAAAAC/heartbeat-heart.gif", width=80)
with col_h2:
    st.markdown("<h1 style='color: #004D40;'>HealthGuard: ডায়াবেটিস নির্ণয় কেন্দ্র</h1>", unsafe_allow_html=True)

st.write("---")

# ৬. ইনপুট সেকশন
st.markdown('<div class="input-container">', unsafe_allow_html=True)
st.subheader("📋 রোগীর তথ্য দিন")

c1, c2, c3 = st.columns(3)
with c1:
    pregnancies = st.number_input('গর্ভাবস্থা (Pregnancies)', 0, 20, 0)
    glucose = st.number_input('গ্লুকোজ (Glucose)', 0, 500, 120)
    bp = st.number_input('রক্তচাপ (BP)', 0, 200, 70)
with c2:
    skin = st.number_input('স্কিন থিকনেস', 0, 100, 20)
    insulin = st.number_input('ইনসুলিন (Insulin)', 0, 900, 79)
    bmi = st.number_input('বিএমআই (BMI)', 0.0, 70.0, 25.0)
with c3:
    dpf = st.number_input('বংশগত ঝুঁকি (Pedigree)', 0.0, 3.0, 0.5)
    age = st.number_input('বয়স (Age)', 1, 120, 30)

st.markdown('</div>', unsafe_allow_html=True)

# ৭. বাটন এবং রেজাল্ট
if st.button('🔍 ফলাফল দেখুন (Analyze)'):
    
    with st.spinner('AI আপনার রিপোর্ট চেক করছে...'):
        time.sleep(2)
        
        input_data = np.asarray((pregnancies, glucose, bp, skin, insulin, bmi, dpf, age)).reshape(1,-1)
        std_data = scaler.transform(input_data)
        prediction = model.predict(std_data)
        
        st.write("")
        
        if prediction[0] == 0:
            st.markdown("""
                <div class="result-box" style="background-color: #D1E7DD; color: #0F5132;">
                    <h1>✅ ফলাফল: নেগেটিভ (সুস্থ)</h1>
                    <p style="color: #0F5132 !important;">অভিনন্দন! আপনার ডায়াবেটিসের কোনো লক্ষণ পাওয়া যায়নি।</p>
                </div>
            """, unsafe_allow_html=True)
            st.balloons()
        else:
            st.markdown("""
                <div class="result-box" style="background-color: #F8D7DA; color: #842029;">
                    <h1>⚠️ ফলাফল: পজিটিভ (ঝুঁকি আছে)</h1>
                    <p style="color: #842029 !important;">সতর্কতা: আপনার রিপোর্টে ডায়াবেটিসের লক্ষণ দেখা যাচ্ছে।</p>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                <div style="background-color: #FFF3CD; padding: 15px; border-radius: 10px; border-left: 5px solid #FFC107; margin-top: 15px;">
                    <h3 style="color: #856404 !important;">🩺 জরুরি পরামর্শ:</h3>
                    <ul style="color: #856404 !important;">
                        <li>দ্রুত একজন বিশেষজ্ঞ ডাক্তারের পরামর্শ নিন।</li>
                        <li>চিনি, মিষ্টি ও ফাস্টফুড বাদ দিন।</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
