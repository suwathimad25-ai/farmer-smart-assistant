import streamlit as st

st.set_page_config(page_title="Farmer Smart Assistant", page_icon="🌾")

st.title("🌾 Farmer Smart Assistant")
st.write("AI-based prompt automation for farmers")

crop = st.text_input("🌱 Crop Name")
location = st.text_input("📍 Location")
problem = st.text_area("❓ Describe the problem")

if st.button("Get Solution"):
    if crop and problem:
        st.subheader("✅ Suggested Solution")

        st.write(f"""
        🔍 **Problem Analysis**  
        Crop: {crop}  
        Location: {location}

        🌿 **Possible Reason**  
        Nutrient deficiency or pest issue.

        🛠️ **Solution**  
        • Apply organic compost  
        • Spray neem oil once in 7 days  
        • Ensure proper irrigation

        ⚠️ **Note:** This is an AI-generated suggestion.
        """)
    else:
        st.warning("Please enter crop name and problem")
