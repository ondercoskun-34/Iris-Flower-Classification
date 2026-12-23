
import streamlit as st  # Web uygulaması
import pandas as pd  # Veri işleme
import pickle  # Eğitilmiş modeli yükleme
import base64  # Arka plan fotoğrafını kodlama
from pathlib import Path  # Dosya yollarını yönetme

# Sayfa ayarları
st.set_page_config(
    page_title="Botanical AI | Iris Classification",
    page_icon="🌿",
    layout="centered"
)

# Proje klasörünü belirle
base_dir = Path(__file__).resolve().parent

# Eğitilmiş modeli yükle
@st.cache_resource
def load_model():
    with open(base_dir / "iris_model.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()  # Modeli kullanıma hazırla

# Arka plan fotoğrafını yükle
image_path = base_dir / "iris_background.jpg"

if image_path.exists():
    image_data = base64.b64encode(image_path.read_bytes()).decode()
    background = f"url('data:image/jpeg;base64,{image_data}')"
else:
    background = "linear-gradient(135deg, #cce6b5, #f4fae9)"

# Arayüz tasarımı
st.markdown("""
<style>

.stApp {
    background-image: linear-gradient(
        rgba(240, 250, 230, 0.30),
        rgba(240, 250, 230, 0.45)
    ), BACKGROUND_IMAGE;
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    color: #244c30;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 900px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Ana başlık */
.hero {
    background: linear-gradient(120deg, #174c35, #478c48, #8dbd63);
    border: 2px solid #b9dba2;
    border-radius: 28px;
    padding: 32px;
    text-align: center;
    box-shadow: 0 10px 30px #234b3540;
    margin-bottom: 25px;
}

.hero-title {
    font-size: 40px;
    font-weight: 900;
    color: white;
    letter-spacing: 2px;
}

.hero-subtitle {
    font-size: 19px;
    color: #efffe5;
    margin-top: 10px;
}

.tag {
    display: inline-block;
    background: #dff2bd;
    color: #285333;
    padding: 9px 22px;
    border-radius: 30px;
    font-size: 14px;
    font-weight: 800;
    margin-top: 15px;
}

h1, h2, h3 {
    color: #214e35 !important;
    font-weight: 800 !important;
}

/* Bölüm başlıkları */
.section-title {
    background: rgba(250, 255, 243, 0.95);
    color: #245b39;
    border: 2px solid #b4d697;
    border-radius: 16px;
    padding: 16px 20px;
    font-size: 23px;
    font-weight: 800;
    margin: 15px 0;
}

/* Model başarı kartları */
[data-testid="stMetric"] {
    background: #fafff3;
    border: 2px solid #b4d697;
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0 5px 15px #315b2520;
}

[data-testid="stMetricValue"] {
    color: #28663d;
    font-weight: 900;
}

[data-testid="stMetricLabel"] p {
    color: #46663c;
    font-weight: 700;
}

/* Ölçüm başlıkları */
[data-testid="stWidgetLabel"] p {
    color: #244c30 !important;
    font-size: 18px !important;
    font-weight: 800 !important;
}

/* Ölçüm giriş alanları */
[data-testid="stNumberInput"] {
    background: #f7ffed;
    border: 3px solid #b4d697;
    padding: 20px;
    border-radius: 22px;
    margin-bottom: 14px;
    box-shadow: 0 5px 15px #315b2520;
}

[data-testid="stNumberInput"] input {
    background: #ffffff;
    color: #285b37;
    font-size: 25px;
    font-weight: 800;
    min-height: 55px;
}

[data-testid="stNumberInput"] button {
    background: #d8ebc7;
    color: #285b37;
    min-height: 55px;
    min-width: 50px;
    border-radius: 10px;
}

[data-testid="stNumberInput"] button:hover {
    background: #a7ce85;
    color: #174c35;
}

/* Tahmin butonu */
.stButton > button {
    width: 100%;
    min-height: 78px;
    border-radius: 24px;
    background: linear-gradient(120deg, #245c36, #83b94e);
    border: 3px solid #b5d88d;
    color: white;
    box-shadow: 0 8px 22px #285b3550;
    transition: all 0.2s ease;
}

.stButton > button p {
    font-size: 23px !important;
    font-weight: 900 !important;
    color: white !important;
}

.stButton > button:hover {
    background: linear-gradient(120deg, #397b43, #9bc96b);
    border-color: #e0f3c5;
    color: white;
    transform: translateY(-3px);
}

/* Uygulama sekmeleri */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    background: #e6f2d9;
    border-radius: 18px;
    padding: 9px;
}

.stTabs [data-baseweb="tab"] {
    background: #fafff4;
    border-radius: 14px;
    padding: 12px 18px;
    min-height: 55px;
    flex: 1;
}

.stTabs [data-baseweb="tab"] p {
    font-size: 16px !important;
    font-weight: 800 !important;
    color: #315b35 !important;
}

.stTabs [aria-selected="true"] {
    background: #438b49 !important;
}

.stTabs [aria-selected="true"] p {
    color: white !important;
}

/* Ana tahmin sonucu */
.result {
    background: linear-gradient(120deg, #235c39, #86b957);
    border: 3px solid #d2e9b7;
    padding: 38px;
    border-radius: 28px;
    text-align: center;
    color: white;
    box-shadow: 0 10px 30px #234b3550;
    margin-top: 22px;
    margin-bottom: 25px;
}

.result-icon {
    font-size: 65px;
}

.result-label {
    font-size: 16px;
    font-weight: 700;
    letter-spacing: 3px;
    color: white;
}

.result-species {
    font-size: 42px;
    font-weight: 900;
    font-style: italic;
    margin-top: 12px;
    color: white;
}

.result-description {
    font-size: 16px;
    margin-top: 12px;
    color: #efffe5;
}

/* Tür olasılık kartları */
.probability-card {
    background: rgba(250, 255, 243, 0.97);
    border: 2px solid #b4d697;
    border-radius: 20px;
    padding: 22px;
    margin-bottom: 14px;
    box-shadow: 0 5px 15px #315b2520;
}

.probability-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
}

.species-name {
    font-size: 21px;
    font-weight: 800;
    font-style: italic;
    color: #285b37;
}

.probability-value {
    background: #dcefc7;
    color: #285b37;
    padding: 10px 20px;
    border-radius: 14px;
    font-size: 23px;
    font-weight: 900;
}

.progress-background {
    height: 26px;
    background: #dcebcf;
    border-radius: 20px;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #367e42, #9bce65);
    border-radius: 20px;
}

/* Proje açıklaması */
.about-card {
    background: rgba(250, 255, 243, 0.97);
    border: 2px solid #b4d697;
    padding: 25px;
    border-radius: 22px;
    color: #285b37;
    font-size: 17px;
    line-height: 1.8;
}

/* Alt bilgi */
.footer {
    background: #f4fae9;
    border: 2px solid #c1dda8;
    border-radius: 18px;
    padding: 22px;
    text-align: center;
    color: #46663c;
    margin-top: 30px;
    font-size: 14px;
}

</style>
""".replace("BACKGROUND_IMAGE", background),
unsafe_allow_html=True)

# Ana başlık
st.markdown("""
<div class="hero">
<div style="font-size:55px;">🌿</div>
<div class="hero-title">BOTANICAL AI</div>
<div class="hero-subtitle">Iris Flower Species Classification</div>
<div class="tag">BIOLOGY × MACHINE LEARNING</div>
</div>
""", unsafe_allow_html=True)

# Model başarı göstergeleri
c1, c2, c3, c4 = st.columns(4)

c1.metric("Samples", "147")
c2.metric("Species", "3")
c3.metric("Test Accuracy", "100%")
c4.metric("Macro F1", "100%")

# Uygulama sekmeleri
tab1, tab2, tab3 = st.tabs([
    "🌸 Species Prediction",
    "📊 Model Performance",
    "🌱 About"
])

# ==========================================
# 1. TÜR TAHMİNİ
# ==========================================

with tab1:

    st.markdown(
        '<div class="section-title">🌿 Floral Measurements</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        sepal_length = st.number_input(
            "Sepal Length (cm)",
            min_value=4.0,
            max_value=8.0,
            value=5.1,
            step=0.1,
            format="%.2f"
        )  # Çanak yaprak uzunluğu

        sepal_width = st.number_input(
            "Sepal Width (cm)",
            min_value=2.0,
            max_value=4.5,
            value=3.5,
            step=0.1,
            format="%.2f"
        )  # Çanak yaprak genişliği

    with col2:

        petal_length = st.number_input(
            "Petal Length (cm)",
            min_value=1.0,
            max_value=7.0,
            value=1.4,
            step=0.1,
            format="%.2f"
        )  # Taç yaprak uzunluğu

        petal_width = st.number_input(
            "Petal Width (cm)",
            min_value=0.1,
            max_value=2.5,
            value=0.2,
            step=0.1,
            format="%.2f"
        )  # Taç yaprak genişliği

    # Tahmin butonunu ortala
    left, center, right = st.columns([1, 2, 1])

    with center:
        predict = st.button(
            "🌿 IDENTIFY SPECIES",
            width="stretch"
        )

    if predict:

        # Modelin beklediği giriş verisini oluştur
        x = pd.DataFrame({
            "sepal_length": [sepal_length],
            "sepal_width": [sepal_width],
            "petal_length": [petal_length],
            "petal_width": [petal_width]
        })

        x = x[model.feature_names_in_]  # Sütun sırasını koru

        prediction = model.predict(x)[0]  # Türü tahmin et

        probabilities = model.predict_proba(x)[0]  # Tür olasılıklarını hesapla

        species_name = str(prediction).replace("-", " ").capitalize()

        # Düzeltilmiş ana tahmin sonucu
        st.markdown(f"""
<div class="result">
<div class="result-icon">🌸</div>
<div class="result-label">IDENTIFIED SPECIES</div>
<div class="result-species">{species_name}</div>
<div class="result-description">Machine Learning Classification</div>
</div>
""", unsafe_allow_html=True)

        # Olasılık bölümü başlığı
        st.markdown(
            '<div class="section-title">🌱 Species Probabilities</div>',
            unsafe_allow_html=True
        )

        # Düzeltilmiş tür olasılık kartları
        for species, probability in zip(
            model.classes_, probabilities
        ):

            name = str(species).replace("-", " ").capitalize()  # Tür adı
            percentage = probability * 100  # Yüzdelik olasılık

            st.markdown(f"""
<div class="probability-card">
<div class="probability-header">
<div class="species-name">🌸 {name}</div>
<div class="probability-value">{percentage:.2f}%</div>
</div>
<div class="progress-background">
<div class="progress-fill" style="width:{percentage}%;"></div>
</div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 2. MODEL PERFORMANSI
# ==========================================

with tab2:

    st.markdown(
        '<div class="section-title">📊 Classification Model Comparison</div>',
        unsafe_allow_html=True
    )

    # Notebook model sonuçları
    results = pd.DataFrame({
        "Model": [
            "MultinomialNB",
            "KNeighborsClassifier",
            "LogisticRegression",
            "RandomForestClassifier",
            "GradientBoostingClassifier",
            "DecisionTreeClassifier",
            "AdaBoostClassifier",
            "BernoulliNB"
        ],
        "Accuracy": [
            1.0000, 1.0000, 0.9667, 0.9667,
            0.9667, 0.9333, 0.9333, 0.3333
        ],
        "Macro F1": [
            1.0000, 1.0000, 0.9666, 0.9666,
            0.9666, 0.9333, 0.9333, 0.1667
        ]
    })

    st.dataframe(
        results,
        hide_index=True,
        width="stretch"
    )  # Model sonuç tablosu

    st.bar_chart(
        results.set_index("Model")["Accuracy"],
        color="#559b48"
    )  # Model başarı grafiği

    st.success(
        "MultinomialNB and KNN achieved 100% accuracy "
        "on the 30-sample test set."
    )

    st.info(
        "Performance on unseen data may differ."
    )

# ==========================================
# 3. PROJE HAKKINDA
# ==========================================

with tab3:

    st.markdown(
        '<div class="section-title">🌱 Botanical Intelligence</div>',
        unsafe_allow_html=True
    )

    # Düzeltilmiş proje açıklaması
    st.markdown("""
<div class="about-card">
<p>This project combines botanical science and machine learning to identify iris species using morphological flower measurements.</p>
<hr>
<b>🌸 Target Species</b>
<ul>
<li><i>Iris setosa</i></li>
<li><i>Iris versicolor</i></li>
<li><i>Iris virginica</i></li>
</ul>
<hr>
<b>Dataset:</b> 147 samples<br>
<b>Training Samples:</b> 117<br>
<b>Test Samples:</b> 30<br>
<b>Features:</b> 4 morphological measurements<br>
<b>Algorithms:</b> 8 classification models<br>
<b>Selected Model:</b> MultinomialNB<br>
<b>Test Accuracy:</b> 100%<br>
<b>Macro F1 Score:</b> 100%<br>
<hr>
<a href="https://archive.ics.uci.edu/dataset/53/iris" target="_blank">UCI Iris Dataset</a>
</div>
""", unsafe_allow_html=True)

# Alt bilgi
st.markdown("""
<div class="footer">
<div style="font-size:28px;">🌿</div>
<b>Önder Coşkun | Data Scientist</b><br>
Botanical Intelligence • Biology & Machine Learning
</div>
""", unsafe_allow_html=True)
