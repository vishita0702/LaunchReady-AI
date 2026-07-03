import streamlit as st
from utils.ai import generate_launch_plan, generate_brand_identity
from utils.pdf_generator import create_pdf

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="LaunchReady AI",
    page_icon="🚀",
    layout="wide"
)

# ---------------- SIDEBAR ---------------- #

with st.sidebar:

    st.title("🚀 LaunchReady AI")

    st.markdown("""
### About

LaunchReady AI helps aspiring entrepreneurs transform a business idea into a practical launch plan.

### Features

- 💡 Business Name Generator
- 📌 Business Overview
- 🎯 Target Audience
- 📣 Marketing Ideas
- ✅ Launch Checklist
- 📄 Download as PDF

---

Built with ❤️ using

- Python
- Streamlit
- Gemini AI
""")

# ---------------- HEADER ---------------- #

st.title("🚀 LaunchReady AI")

st.caption("Turn your business idea into a practical launch plan using AI.")

st.write(
    "Describe your business idea below and receive actionable recommendations in seconds."
)

# ---------------- EXAMPLE IDEAS ---------------- #

with st.expander("💡 Need Business Ideas?"):

    st.markdown("""
Try one of these:

- Premium Chocolate Brand
- Home Bakery
- Coffee Subscription Business
- Handmade Jewellery Store
- Graphic Design Agency
- Fitness Coaching
- AI Study Assistant
- Sustainable Clothing Brand
""")

st.divider()

# ---------------- INPUT SECTION ---------------- #

left, right = st.columns([2,1])

with left:

    business_idea = st.text_area(
        "📝 Describe Your Business",
        placeholder="Example: I want to start a premium chocolate brand that sells handcrafted chocolates online.",
        height=220
    )

with right:

    category = st.selectbox(
        "📂 Business Category",
        [
            "E-commerce",
            "Food & Beverage",
            "Technology",
            "Fashion",
            "Education",
            "Health & Fitness",
            "Services",
            "Other"
        ]
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        name_button = st.button(
            "💡 Brand Identity",
            use_container_width=True
        )

    with col2:
        generate_button = st.button(
            "🚀 Launch Plan",
            use_container_width=True
        )

st.divider()

# ---------------- BUSINESS NAMES ---------------- #

if name_button:

    if business_idea.strip() == "":
        st.warning("Please enter your business idea.")

    else:

        with st.spinner("Generating business names..."):

            try:

                brand = generate_brand_identity(business_idea)

                st.subheader("🎨 Brand Identity")

                with st.container(border=True):
                    st.markdown(brand)

            except Exception as e:
                st.error(f"Error: {e}")

# ---------------- LAUNCH PLAN ---------------- #

if generate_button:

    if business_idea.strip() == "":
        st.warning("Please enter your business idea.")

    else:

        with st.spinner("Generating your personalized launch plan..."):

            try:

                result = generate_launch_plan(
                    business_idea,
                    category
                )

                st.session_state["result"] = result

                st.subheader("📋 Your Launch Plan")

                with st.container(border=True):
                    st.markdown(result)

            except Exception as e:

                st.error(f"Error: {e}")

# ---------------- PDF DOWNLOAD ---------------- #

if "result" in st.session_state:

    st.write("")

    pdf = create_pdf(st.session_state["result"])

    st.download_button(
        label="📄 Download Launch Plan",
        data=pdf,
        file_name="LaunchPlan.pdf",
        mime="application/pdf",
        use_container_width=True
    )

# ---------------- FOOTER ---------------- #

st.divider()

st.caption("© 2026 LaunchReady AI | Built with Streamlit & Gemini AI")