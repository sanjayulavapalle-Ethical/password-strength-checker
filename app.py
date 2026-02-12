import streamlit as st
import re

st.set_page_config(page_title="Password Strength Checker", page_icon="🔐")

st.title("🔐 Password Strength Checker")
st.write("Check how strong your password is")

def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    if score <= 2:
        return "WEAK ❌"
    elif score <= 4:
        return "MEDIUM ⚠️"
    else:
        return "STRONG ✅"

password = st.text_input("Enter your password", type="password")

if password:
    result = check_password_strength(password)
    st.subheader(f"Password Strength: {result}")
