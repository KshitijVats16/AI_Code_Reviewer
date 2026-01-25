import streamlit as st
import os
import re
from openai import OpenAI
from dotenv import load_dotenv

# 1. Setup & API Integration
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("🔑 API Key not found! Please check your .env file.")
    st.stop()

client = OpenAI(api_key=api_key)

# 2. Page Configuration & UI Styling
st.set_page_config(page_title="AI Code Reviewer", layout="centered")

# Custom CSS for Center Alignment, Bolder Text, and Lighter Background
st.markdown("""
    <style>
    /* 1. Hide the sidebar completely */
    [data-testid="stSidebar"] {
        display: none;
    }

    /* 2. Center and constrain the main content width for a cleaner look */
    .block-container {
        max-width: 900px;
        padding-top: 2rem;
        padding-bottom: 5rem;
    }

    /* 3. Lighter Background & Global Bolder Text */
    .stApp {
        background-color: #1c2128; 
        color: #c9d1d9;
        font-weight: 700; 
    }
    
    /* 4. Remove Blue Highlighting from Tabs */
    .stTabs [aria-selected="true"] {
        background-color: #30363d !important;
        color: #ffffff !important;
        border-bottom: 2px solid #f0f6fc !important;
    }
    
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        background-color: #238636;
        color: white;
        border: none;
        padding: 0.6rem;
        font-weight: 800;
    }
    
    .stButton>button:hover {
        background-color: #2ea043;
    }

    /* Force boldness on all text elements */
    p, span, label, h1, h2, h3 {
        font-weight: 700 !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ AI Code Review & Documentation Assistant")
st.markdown("---")

# 3. Input Selection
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

# 4. Analysis Logic with Prompt Chaining
if code_content:
    if st.button("🚀 Run Chained Analysis"):
        with st.spinner(f"Reviewing your {language_choice.lower()} code and generating report..."):
            try:
                # --- CHAIN 1: THE AUDITOR ---
                step1_prompt = f"Analyze this {language_choice} code for logic errors and security risks. Return: 1. Code Smells 2. How to Fix. Code: {code_content}"
                res1 = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": step1_prompt}], temperature=0.2)
                auditor_report = res1.choices[0].message.content

                # --- CHAIN 2: THE ARCHITECT ---
                step2_prompt = f"Using this audit: {auditor_report}, refactor the code: {code_content}. Return: 3. Refactored Code 4. Complexity Analysis."
                res2 = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": step2_prompt}], temperature=0.1)
                architect_report = res2.choices[0].message.content

                # --- CHAIN 3: THE DOCUMENTER ---
                step3_prompt = f"Based on: {architect_report}, generate: 5. README 6. Visual Call Graph (DOT code) 7. Limitations."
                res3 = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": step3_prompt}], temperature=0.1)
                documenter_report = res3.choices[0].message.content

                full_report = f"{auditor_report}\n\n{architect_report}\n\n{documenter_report}"

                # 5. UI Layout for Results (Stacked vertically for centered layout)
                st.markdown("---")
                st.subheader("📝 Original Code")
                st.code(code_content, language=language_choice.lower())
                
                st.markdown("---")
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
    # NEW: Helper function to fetch code from GitHub
def fetch_github_file(url):
    """
    Fetch a single file from GitHub
    Example: https://github.com/username/repo/blob/main/file.py
    """
    try:
        # Convert GitHub URL to raw content URL
        if "github.com" in url and "/blob/" in url:
            raw_url = url.replace("github.com", "raw.githubusercontent.com").replace("/blob/", "/")
            response = requests.get(raw_url)
            if response.status_code == 200:
                return response.text, True
            else:
                return f"Error: Could not fetch file (Status: {response.status_code})", False
        else:
            return "Error: Please provide a valid GitHub file URL", False
    except Exception as e:
        return f"Error fetching from GitHub: {str(e)}", False

# 3. Input Selection - NOW WITH GITHUB TAB
tab1, tab2, tab3 = st.tabs(["📁 Upload Source File", "📝 Paste Source Code", "🔗 GitHub URL"])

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

# NEW: GitHub Tab
with tab3:
    st.markdown("**Paste GitHub file URL:**")
    st.caption("Example: https://github.com/username/repo/blob/main/script.py")
    
    github_url = st.text_input(
        "GitHub URL:", 
        placeholder="https://github.com/username/repo/blob/main/file.py",
        label_visibility="collapsed"
    )
    
    if st.button("🔍 Fetch from GitHub"):
        if github_url:
            with st.spinner("Fetching code from GitHub..."):
                fetched_code, success = fetch_github_file(github_url)
                
                if success:
                    code_content = fetched_code
                    
                    # Auto-detect language from URL
                    if github_url.endswith(".py"):
                        language_choice = "Python"
                    elif github_url.endswith(".java"):
                        language_choice = "Java"
                    
                    st.success(f"✅ Successfully fetched code from GitHub! ({len(code_content)} characters)")
                else:
                    st.error(fetched_code)  # Show error message
        else:
            st.warning("⚠️ Please enter a GitHub URL")

language_choice = st.selectbox("Confirm Language:", ["Python", "Java"], index=0 if language_choice == "Python" else 1)

# 4. Analysis Logic with Prompt Chaining (UNCHANGED)
if code_content:
    if st.button("🚀 Run Chained Analysis"):
        with st.spinner(f"Reviewing your {language_choice.lower()} code and generating report..."):
            try:
                # --- CHAIN 1: THE AUDITOR ---
                step1_prompt = f"Analyze this {language_choice} code for logic errors and security risks. Return: 1. Code Smells 2. How to Fix. Code: {code_content}"
                res1 = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": step1_prompt}], temperature=0.2)
                auditor_report = res1.choices[0].message.content

                # --- CHAIN 2: THE ARCHITECT ---
                step2_prompt = f"Using this audit: {auditor_report}, refactor the code: {code_content}. Return: 3. Refactored Code 4. Complexity Analysis."
                res2 = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": step2_prompt}], temperature=0.1)
                architect_report = res2.choices[0].message.content

                # --- CHAIN 3: THE DOCUMENTER ---
                step3_prompt = f"Based on: {architect_report}, generate: 5. README 6. Visual Call Graph (DOT code) 7. Limitations."
                res3 = client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": step3_prompt}], temperature=0.1)
                documenter_report = res3.choices[0].message.content

                full_report = f"{auditor_report}\n\n{architect_report}\n\n{documenter_report}"

                # 5. UI Layout for Results (Stacked vertically for centered layout)
                st.markdown("---")
                st.subheader("📝 Original Code")
                st.code(code_content, language=language_choice.lower())
                
                st.markdown("---")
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
    st.info("💡 Please upload, paste code, or fetch from GitHub to start the review.")