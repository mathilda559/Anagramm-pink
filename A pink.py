import streamlit as st
import random
import re

def generate_anagram(s):
    letters = re.findall(r'[A-Za-zÄäÖöÜüß]', s)
    if not letters:
        return ""
    random.shuffle(letters)
    anagram = letters[0].upper() + ''.join(letter.lower() for letter in letters[1:])
    return anagram

def set_background_color(color_hex):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: {color_hex};
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

def main():
    st.set_page_config(page_title="Anagramm Generator", layout="wide")
    
    # Hintergrund pink setzen (#FFC0CB ist ein typisches Pink)
    set_background_color("#FFC0CB")

    st.title("Anagramm Generator")
    st.sidebar.header("Einstellungen")
    st.sidebar.write("Diese App erzeugt bis zu 3 zufällige Anagramme aus deinem eingegebenen Satz.")
    
    if 'input_text' not in st.session_state:
        st.session_state.input_text = ""
    if 'anagrams' not in st.session_state:
        st.session_state.anagrams = []

    input_text = st.text_area("Satz eingeben:", value=st.session_state.input_text, height=100)

    if st.button("Anagramme erzeugen") or (input_text != st.session_state.input_text):
        st.session_state.input_text = input_text
        cleaned_text = ''.join(re.findall(r'[A-Za-zÄäÖöÜüß]', input_text))
        if cleaned_text == "":
            st.warning("Bitte gib mindestens einen Buchstaben ein.")
            st.session_state.anagrams = []
        else:
            anagrams = set()
            attempts = 0
            while len(anagrams) < 3 and attempts < 20:
                anagram = generate_anagram(input_text)
                anagrams.add(anagram)
                attempts += 1
            st.session_state.anagrams = list(anagrams)

    if st.button("Neu mischen"):
        if st.session_state.input_text == "" or st.session_state.input_text is None:
            st.warning("Bitte zuerst einen Satz eingeben und 'Anagramme erzeugen' drücken.")
        else:
            anagrams = set()
            attempts = 0
            while len(anagrams) < 3 and attempts < 20:
                anagram = generate_anagram(st.session_state.input_text)
                anagrams.add(anagram)
                attempts += 1
            st.session_state.anagrams = list(anagrams)

    if st.session_state.anagrams:
        st.subheader("Anagramme:")
        for i, anagram in enumerate(st.session_state.anagrams, start=1):
            st.write(f"{i}. {anagram}")

if __name__ == "__main__":
    main()
