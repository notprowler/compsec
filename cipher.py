import streamlit as st

def caesar_cipher(text, shift):
    """
    Encrypts or decrypts text using the Caesar Cipher algorithm.
    """
    result = ""
    
    # Ensure shift is within 0-25 range to handle large numbers
    # We don't handle negative normalization here because the UI input handles it,
    # but the logic below is robust enough.
    shift = shift % 26

    for char in text:
        if char.isalpha():
            # Determine the ASCII offset (65 for 'A', 97 for 'a')
            start = ord('A') if char.isupper() else ord('a')
            
            # Perform the shift
            # (char_code - start + shift) % 26 + start
            original_position = ord(char) - start
            new_position = (original_position + shift) % 26
            new_char = chr(new_position + start)
            result += new_char
        else:
            # Keep non-alphabetic characters unchanged
            result += char
            
    return result

# --- Streamlit UI Configuration ---
st.set_page_config(
    page_title="Caesar Cipher Tool",
    page_icon="🔒",
    layout="centered"
)

# Custom CSS to make it look a bit cleaner
st.markdown("""
<style>
    .stTextArea textarea {
        font-size: 16px;
    }
    .stButton button {
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.title("🔒 Caesar Cipher Tool")
st.markdown("A classic **monoalphabetic substitution** technique. Shift your letters to hide your secrets.")

st.divider()

# --- Controls Section ---
col1, col2 = st.columns(2)

with col1:
    mode = st.radio(
        "Select Mode",
        ["Encrypt", "Decrypt"],
        horizontal=True,
        help="Choose whether to hide or reveal a message."
    )

with col2:
    shift = st.number_input(
        "Shift Key (Rotation)",
        min_value=-100,
        max_value=100,
        value=3,
        step=1,
        help="How many positions to move the alphabet."
    )

# --- Logic for Mode ---
# If Decrypting, we simply invert the shift
effective_shift = shift if mode == "Encrypt" else -shift

# --- Input/Output Section ---
st.subheader("Input")
text_input = st.text_area(
    "Type your message here...", 
    height=150, 
    placeholder="The quick brown fox jumps over the lazy dog."
)

if text_input:
    # Process the text
    result = caesar_cipher(text_input, effective_shift)
    
    st.subheader("Result")
    st.success("Success!")
    st.code(result, language=None) # Using st.code makes it easy to copy
else:
    # Placeholder when empty
    st.info("Enter text above to see the result.")

# --- Footer ---
st.markdown("---")
st.caption("Built with Streamlit • The Caesar Cipher simply rotates the alphabet by the key value.")
