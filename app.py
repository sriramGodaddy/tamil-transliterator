import streamlit as st
import anthropic
import base64
from pathlib import Path
import os

# Load environment variables from .env file
def load_env_file():
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()

load_env_file()

# Configure the page
st.set_page_config(
    page_title="Tamil Script Transliterator",
    page_icon="🔤",
    layout="centered"
)

# Title and description
st.title("🔤 Tamil Script Transliterator")
st.markdown("""
Upload an image containing Tamil script, and this app will extract and **transliterate**
(not translate) the text into English using phonetic Roman script.

**Note**: Transliteration converts Tamil characters to their phonetic English equivalents,
while translation would convert the meaning to English.
""")

# Initialize Anthropic client
@st.cache_resource
def get_anthropic_client():
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        st.error("⚠️ ANTHROPIC_API_KEY environment variable not set!")
        st.info("Please set your API key in the environment or add it to a .env file")
        st.stop()
    return anthropic.Anthropic(api_key=api_key)

client = get_anthropic_client()

def encode_image(image_bytes):
    """Encode image bytes to base64 string"""
    return base64.standard_b64encode(image_bytes).decode("utf-8")

def get_image_media_type(filename):
    """Determine media type from filename"""
    suffix = Path(filename).suffix.lower()
    media_types = {
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.webp': 'image/webp'
    }
    return media_types.get(suffix, 'image/jpeg')

def transliterate_tamil_image(image_bytes, filename):
    """Use Claude to transliterate Tamil script from an image"""

    # Encode image
    image_data = encode_image(image_bytes)
    media_type = get_image_media_type(filename)

    # Create the prompt emphasizing transliteration
    prompt = """Please examine this image and extract any Tamil script you find.

IMPORTANT: I need TRANSLITERATION, not TRANSLATION.

Transliteration means converting Tamil characters into their phonetic Roman/English alphabet equivalents (e.g., "வணக்கம்" becomes "vanakkam").

Please provide:
1. The transliterated text in Roman script (phonetic English)
2. If there are multiple lines or sections, preserve the structure

Do NOT translate the meaning into English. Only convert the Tamil characters to their phonetic Roman script equivalents."""

    try:
        # Call Claude API with vision
        response = client.messages.create(
            model="claude-opus-4-6",
            max_tokens=2048,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": media_type,
                                "data": image_data
                            }
                        },
                        {
                            "type": "text",
                            "text": prompt
                        }
                    ]
                }
            ]
        )

        # Extract text from response
        transliterated_text = response.content[0].text
        return transliterated_text, None

    except anthropic.APIError as e:
        return None, f"API Error: {str(e)}"
    except Exception as e:
        return None, f"Error: {str(e)}"

# File uploader
st.subheader("📤 Upload Image")
uploaded_file = st.file_uploader(
    "Choose an image with Tamil script",
    type=['jpg', 'jpeg', 'png', 'gif', 'webp'],
    help="Supported formats: JPG, JPEG, PNG, GIF, WEBP"
)

if uploaded_file is not None:
    # Display the uploaded image
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(uploaded_file, use_container_width=True)

    # Process button
    if st.button("🔄 Transliterate", type="primary", use_container_width=True):
        with st.spinner("Processing image with Claude..."):
            # Read image bytes
            image_bytes = uploaded_file.read()

            # Transliterate
            result, error = transliterate_tamil_image(image_bytes, uploaded_file.name)

            if error:
                st.error(error)
            elif result:
                # Store in session state
                st.session_state['transliteration'] = result
                st.session_state['filename'] = uploaded_file.name

# Display results if available
if 'transliteration' in st.session_state:
    with col2:
        st.subheader("Transliterated Text")

        # Display the result
        st.text_area(
            "Result",
            value=st.session_state['transliteration'],
            height=300,
            help="Copy this text or download it as a file",
            label_visibility="collapsed"
        )

        # Download button
        st.download_button(
            label="📥 Download as Text File",
            data=st.session_state['transliteration'],
            file_name=f"transliteration_{st.session_state['filename']}.txt",
            mime="text/plain",
            use_container_width=True
        )

# Footer with instructions
st.divider()
st.markdown("""
### 💡 Tips for Best Results:
- Use clear, high-resolution images
- Ensure good lighting and contrast
- Avoid blurry or distorted text
- Images with printed text work better than handwritten text

### 🔐 Privacy Note:
Your images are processed using Claude's API. Please refer to Anthropic's privacy policy for details on data handling.
""")

# Sidebar with info
with st.sidebar:
    st.header("About")
    st.markdown("""
    This app uses **Claude Sonnet 4.5** with vision capabilities to:
    1. Read Tamil script from images
    2. Convert it to Roman script (transliteration)
    3. Provide downloadable text output

    **Powered by:**
    - Anthropic Claude API
    - Streamlit
    """)

    st.divider()

    st.header("Examples")
    st.markdown("""
    **Transliteration vs Translation:**

    Tamil: வணக்கம்
    - Transliteration: vanakkam
    - Translation: hello/greetings

    This app provides the **transliteration**.
    """)
