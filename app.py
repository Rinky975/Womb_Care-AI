import streamlit as st
from PIL import Image

# ---------------- CONFIGURATION ----------------
st.set_page_config(
    page_title="WombCare AI",
    page_icon="🩺",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🩺 WombCare AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Disease Information",
        "Upload Image"
    ]
)

st.sidebar.markdown("---")

st.sidebar.success("AI-Powered Healthcare")

# ---------------- HOME PAGE ----------------
if page == "Home":

    st.title("🩺 WombCare AI")

    st.subheader(
        "Smart Uterine Health Screening"
    )

    # Banner
    banner = Image.open("images/banner.png")

    st.image(
        banner,
        use_container_width=True
    )

    st.markdown("---")

    st.write(
        """
        AI-powered platform for early detection of uterine diseases.
        """
    )

    # Statistics Cards
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Diseases",
            "4"
        )

    with col2:
        st.metric(
            "Accuracy Goal",
            "95%"
        )

    with col3:
        st.metric(
            "AI Modules",
            "5"
        )

    with col4:
        st.metric(
            "Reports",
            "PDF"
        )

    st.markdown("---")

    st.header("✨ Key Features")

    c1, c2 = st.columns(2)

    with c1:
        st.success("✅ Medical Image Upload")
        st.success("✅ Disease Prediction")
        st.success("✅ Confidence Score")
        st.success("✅ Explainable AI")

    with c2:
        st.success("✅ Risk Assessment")
        st.success("✅ PDF Report Generation")
        st.success("✅ Patient History")
        st.success("✅ AI Chatbot")

    st.markdown("---")

    st.header("📈 Project Progress")

    st.progress(20)

    st.info("Current Progress : 20%")

# ---------------- DISEASE INFORMATION ----------------
elif page == "Disease Information":

    st.title("🩺 Uterine Diseases")

    st.subheader("Fibroid")

    st.write("""
    Fibroids are non-cancerous growths in the uterus.
    Common symptoms include:

    - Heavy menstrual bleeding
    - Pelvic pain
    - Frequent urination
    """)

    st.subheader("Ovarian Cyst")

    st.write("""
    Ovarian cysts are fluid-filled sacs on ovaries.

    Symptoms:

    - Pelvic pain
    - Bloating
    - Irregular periods
    """)

    st.subheader("Endometriosis")

    st.write("""
    Endometriosis occurs when tissue similar to the uterine lining grows outside the uterus.

    Symptoms:

    - Severe menstrual cramps
    - Pain during periods
    - Fertility issues
    """)

# ---------------- IMAGE UPLOAD ----------------
elif page == "Upload Image":

    st.title("📤 Upload Ultrasound Image")

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        img = Image.open(uploaded_file)

        st.image(
            img,
            caption="Uploaded Image",
            use_container_width=True
        )

        st.success(
            "Image uploaded successfully!"
        )

# Footer
st.markdown("---")

st.info(
    "⚠️ For educational and research purposes only."
)