import streamlit as st

def process_text(text, shift, mode):
    """
    Encrypts or decrypts text using the Caesar Cipher algorithm.
    Handles both uppercase and lowercase letters, and ignores spaces/punctuation.
    """
    result = ""
    # If we are decrypting, we simply reverse the shift
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            # Determine if the character is uppercase or lowercase to set the ASCII base
            base = ord('A') if char.isupper() else ord('a')
            
            # The core algorithm from the PDF:
            # 1. Convert to ASCII (ord)
            # 2. Subtract base to get 0-25 index
            # 3. Add shift key
            # 4. Modulo 26 to handle the alphabet wrap-around
            # 5. Add base back to get standard ASCII
            # 6. Convert back to character (chr)
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            result += shifted_char
        else:
            # Handle edge cases: spaces and punctuation remain unchanged
            result += char
            
    return result

def main():
    # Set up the UI aesthetics
    st.set_page_config(page_title="DecodeLabs | Project 2", page_icon="🔐")
    
    st.title("🔐 DecodeLabs Project 2")
    st.header("Basic Encryption & Decryption")
    st.markdown("Implement the IPO Cycle using the Caesar Cipher to protect data in transit.")

    st.divider()
    
    # Let the user choose their own shift key as suggested in the Conclusion
    shift_key = st.number_input("Select Shift Key (n):", min_value=1, max_value=25, value=3)

    tab1, tab2 = st.tabs(["🔒 Encrypt", "🔓 Decrypt"])
    
    with tab1:
        st.subheader("Encrypt your message")
        plain_text = st.text_area("Enter Plaintext:", placeholder="Type your message here...", key="plain_input")
        if st.button("Encrypt", use_container_width=True):
            if plain_text:
                encrypted = process_text(plain_text, shift_key, mode="encrypt")
                st.success("Encryption Successful!")
                st.code(encrypted, language="text")
            else:
                st.warning("Please enter some text to encrypt.")

    with tab2:
        st.subheader("Decrypt your message")
        cipher_text = st.text_area("Enter Ciphertext:", placeholder="Paste your encrypted message (e.g. kdppdg) here...", key="cipher_input")
        if st.button("Decrypt", use_container_width=True):
            if cipher_text:
                decrypted = process_text(cipher_text, shift_key, mode="decrypt")
                st.success("Decryption Successful!")
                st.code(decrypted, language="text")
            else:
                st.warning("Please enter some text to decrypt.")

if __name__ == "__main__":
    main()
