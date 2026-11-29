
import streamlit as st
from google import genai

# Page Configuration
st.set_page_config(
    page_title="AI Content Creator",
    page_icon="✍️",
    layout="centered"
)

# Gemini API Configuration
try:
    client = genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )
except Exception:
    client = None

# Application Title
st.title("✍️ AI Content Creator")
st.write("Create amazing content with the power of AI!")

st.divider()

# User Topic
topic = st.text_input(
    "Enter Your Topic",
    placeholder="e.g. Artificial Intelligence in Healthcare"
)

# Content Type
content_type = st.selectbox(
    "Choose Content Type",
    [
        "LinkedIn Post",
        "Instagram Caption",
        "Twitter Post",
        "Professional Email",
        "Blog Outline"
    ]
)

# Tone Selection
tone = st.selectbox(
    "Choose Writing Tone",
    [
        "Professional",
        "Funny",
        "Formal",
        "Friendly"
    ]
)

# Generate Button
if st.button("✨ Generate Content", use_container_width=True):

    if not topic.strip():
        st.warning("Please enter a topic first.")

    elif client is None:
        st.error(
            "Gemini API key is missing. "
            "Please configure GEMINI_API_KEY in Streamlit Secrets."
        )

    else:
        prompt = f"""
        You are a professional content writer.

        Create a {content_type} about:
        {topic}

        Writing tone: {tone}

        Make the content engaging, clear and useful.
        Follow the correct format for the selected content type.
        """

        try:
            with st.spinner("AI is creating your content..."):

                response = client.models.generate_content(
                    model="gemini-3.1-flash-lite",
                    contents=prompt
                )

            st.subheader("Your Generated Content")

            generated_content = response.text

            st.write(generated_content)

            st.download_button(
                label="📥 Download Content",
                data=generated_content,
                file_name="generated_content.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:
            st.error(f"Something went wrong: {e}")

st.divider()

st.caption("Powered by Google Gemini AI | AI Content Creator")
