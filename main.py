import streamlit as st
import os
import re
from openai import OpenAI
from dotenv import load_dotenv

# 1. Setup & API Integration
# load_dotenv() reads the .env file locally so your key stays off GitHub
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("🔑 API Key not found! Please check your .env file.")
    st.stop()

client = OpenAI(api_key=api_key)

# 2. Page Configuration & UI Styling
st.set_page_config(page_title="AI Code Reviewer", layout="wide")

# Custom CSS for the "Attractive" Dark Theme
st.markdown("""
    <style>
    .stApp {
        background-color: #0d1117;
        color: #c9d1d9;
    }
    [data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #30363d;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        background-color: #238636;
        color: white;
        border: none;
        padding: 0.6rem;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #2ea043;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1f6feb !important;
        color: white !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ AI Code Review & Documentation Assistant")
st.markdown("---")

# 3. Sidebar (Fully Cleaned as requested)
with st.sidebar:
    st.empty() 

# 4. Input Selection
tab1, tab2 = st.tabs(["📁 Upload Source File", "📝 Paste Source Code"])

code_content = ""
language_choice = "Python" 

with tab1:
    uploaded_file = st.file_uploader("Upload .py or .java file", type=["py", "java"])
    if uploaded_file:
        code_content = uploaded_file.read().decode("utf-8")
        language_choice = "Python" if uploaded_file.name.endswith(".py") else "Java"

with tab2:
    pasted_code = st.text_area("Paste your code here:", height=250)
    if pasted_code:
        code_content = pasted_code
        if "public class" in pasted_code or "System.out" in pasted_code:
            language_choice = "Java"

language_choice = st.selectbox("Confirm Language:", ["Python", "Java"], index=0 if language_choice == "Python" else 1)

# 5. Analysis Logic with Prompt Chaining
if code_content:
    if st.button("🚀 Run Chained Analysis"):
        with st.spinner(f"Reviewing your {language_choice.lower()} code and generating report..."):
            try:
                # --- CHAIN 1: THE AUDITOR (Logic & Security) ---
                step1_prompt = f"""
                Analyze this {language_choice} code for logic errors, smells, and security risks. 
                Return exactly these two sections:
                1. **Code Smells & Risks**
                2. **How to Fix**: Explain step-by-step how to fix it without giving full code.
                
                Code:
                {code_content}
                """
                res1 = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": step1_prompt}], temperature=0.2)
                auditor_report = res1.choices[0].message.content

                # --- CHAIN 2: THE ARCHITECT (Refactoring & Efficiency) ---
                step2_prompt = f"""
                Using the analysis below:
                {auditor_report}
                
                Refactor the original code. Provide:
                3. **Refactored Code**
                4. **Complexity Analysis**: Big O notation for original vs refactored.
                
                Original Code:
                {code_content}
                """
                res2 = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": step2_prompt}], temperature=0.1)
                architect_report = res2.choices[0].message.content

                # --- CHAIN 3: THE DOCUMENTER (Visualization & README) ---
                step3_prompt = f"""
                Based on this refactored code:
                {architect_report}
                
                Generate:
                5. **README**: Professional documentation.
                6. **Visual Call Graph**: Provide the DOT code for Graphviz (wrapped in ```dot blocks).
                7. **Limitations**: AI disclaimer.
                """
                res3 = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": step3_prompt}], temperature=0.1)
                documenter_report = res3.choices[0].message.content

                # Combine for the UI
                full_report = f"{auditor_report}\n\n{architect_report}\n\n{documenter_report}"

                # 6. UI Layout for Results
                col1, col2 = st.columns([1, 1.2])
                
                with col1:
                    st.subheader("📝 Original Code")
                    st.code(code_content, language=language_choice.lower())
                
                with col2:
                    st.subheader("✨ AI Chained Audit Report")
                    
                    dot_match = re.search(r"```dot\n(.*?)\n```", full_report, re.DOTALL)
                    clean_report = re.sub(r"```dot\n(.*?)\n```", "", full_report, flags=re.DOTALL)
                    
                    st.markdown(clean_report)
                    
                    if dot_match:
                        st.markdown("### 📊 Call Graph Visualization")
                        st.graphviz_chart(dot_match.group(1))
                    
                    st.download_button("📥 Download Full Report", full_report, "chained_report.txt")

            except Exception as e:
                st.error(f"Error during chained analysis: {e}")
else:
    st.info("💡 Please upload or paste code to start the review.")