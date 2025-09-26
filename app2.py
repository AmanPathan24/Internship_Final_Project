import streamlit as st
import json
import requests
import time
from io import BytesIO

# -------------------------
# Streamlit Page Config
# -------------------------
st.set_page_config(
    page_title="AI Code Documentation Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------
# Hugging Face Config
# -------------------------

# SAFER: Store your Hugging Face Token in .streamlit/secrets.toml
HF_TOKEN = st.secrets["HF_TOKEN"]  # No default ""
HF_API_URL = "https://api-inference.huggingface.co/models/"

# -------------------------
# System Prompt Template
# -------------------------
SYSTEM_PROMPT = """You are a professional AI Code Documentation Assistant.
Your task is to analyze source code and generate a complete, structured, and ready-to-use documentation package.

Rules:
1. Analyze all functions, classes, modules, and logic.
2. Provide project overview in plain English.
3. Document each function/class with purpose, params, return values, exceptions.
4. Generate README.md (Title, Description, Installation, Usage, Requirements).
5. Summarize execution flow with arrow notation (Flowchart).
6. Suggest improvements for readability, modularity, efficiency.

Output JSON only:
{
  "project_overview": "...",
  "documentation": "...",
  "readme": "...",
  "flowchart_steps": "...",
  "suggestions": "..."
}
"""

# -------------------------
# Hugging Face API Query
# -------------------------
def query_huggingface_model(model_name, payload, retries=3):
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    url = HF_API_URL + model_name

    for attempt in range(retries):
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=60)

            if response.status_code == 503:
                st.warning(f"⏳ Model loading... (Attempt {attempt+1}/{retries})")
                time.sleep(10)
                continue
            elif response.status_code == 200:
                return response.json()
            else:
                st.error(f"❌ API Error {response.status_code}: {response.text}")
                return None

        except requests.exceptions.RequestException as e:
            st.error(f"⚠️ Request failed: {e}")
            if attempt < retries - 1:
                time.sleep(5)
            continue
    return None

# -------------------------
# Documentation Generator
# -------------------------
def generate_documentation_with_hf(code_content, model_name, temperature=0.3, max_tokens=4000):
    prompt = f"{SYSTEM_PROMPT}\n\nHere is the source code:\n\n```\n{code_content}\n```\n\nGenerate documentation in JSON:"
    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": max_tokens,
            "temperature": temperature,
            "do_sample": True,
            "top_p": 0.9,
            "return_full_text": False,
        },
    }
    return query_huggingface_model(model_name, payload)

# -------------------------
# Parse Model Response
# -------------------------
def parse_model_response(response):
    if not response:
        return None
    try:
        if isinstance(response, list) and len(response) > 0:
            generated_text = response[0].get("generated_text", "")
        elif isinstance(response, dict):
            generated_text = response.get("generated_text", "")
        else:
            generated_text = str(response)

        # Extract JSON portion
        json_start = generated_text.find("{")
        json_end = generated_text.rfind("}") + 1
        if json_start != -1 and json_end > json_start:
            return json.loads(generated_text[json_start:json_end])

        # Fallback if JSON not valid
        return {
            "project_overview": "Analysis complete. Could not parse structured JSON.",
            "documentation": generated_text,
            "readme": "# Project Documentation\n\nNo structured README generated.",
            "flowchart_steps": "Start → Code Analysis → Documentation → End",
            "suggestions": "Improve code structure and comments for better AI docs.",
        }
    except Exception as e:
        st.error(f"⚠️ Failed to parse response: {e}")
        return None

# -------------------------
# UI - Header
# -------------------------
st.markdown('<h1 style="text-align:center;">🤖 AI Code Documentation Assistant</h1>', unsafe_allow_html=True)
st.info("🚀 Convert your code into professional documentation using Hugging Face models.")

# -------------------------
# Sidebar - Settings
# -------------------------
with st.sidebar:
    st.header("⚙️ Settings")

    model_options = {
        "StarCoder": "bigcode/starcoder",
        "CodeT5+ 770M": "Salesforce/codet5p-770m-py",
        "CodeLlama-7B-Instruct": "codellama/CodeLlama-7b-Instruct-hf"
    }

    selected_model_name = st.selectbox("Model", list(model_options.keys()), index=0)
    selected_model = model_options[selected_model_name]

    temperature = st.slider("Temperature", 0.0, 1.0, 0.3, 0.1)
    max_tokens = st.slider("Max Tokens", 1000, 8000, 4000, 500)

    if st.button("🔌 Test HF Connection"):
        st.write("Testing...")
        test_resp = query_huggingface_model(selected_model, {"inputs": "Hello AI"})
        st.success("✅ Connected!") if test_resp else st.error("❌ Failed")

# -------------------------
# Main Content - Input
# -------------------------
code_content = st.text_area(
    "Paste your code here:",
    height=300,
    placeholder="def hello_world():\n    print('Hello, World!')",
)

# -------------------------
# Generate Button
# -------------------------
if st.button("🚀 Generate Documentation"):
    if not code_content.strip():
        st.error("⚠️ Please provide code input first.")
    else:
        with st.spinner(f"Analyzing with {selected_model_name}..."):
            resp = generate_documentation_with_hf(code_content, selected_model, temperature, max_tokens)
            parsed = parse_model_response(resp)

            if parsed:
                tab1, tab2, tab3, tab4, tab5 = st.tabs(["📋 Overview", "📖 Docs", "📄 README", "🔄 Flow", "💡 Suggestions"])

                with tab1:
                    st.markdown("### Project Overview")
                    st.success(parsed.get("project_overview", "N/A"))

                with tab2:
                    st.markdown("### Detailed Documentation")
                    st.markdown(parsed.get("documentation", "N/A"))

                with tab3:
                    st.markdown("### README.md")
                    readme = parsed.get("readme", "")
                    st.code(readme, language="markdown")
                    st.download_button("📥 Download README", readme.encode(), "README.md", "text/markdown")

                with tab4:
                    st.markdown("### Flowchart")
                    st.code(parsed.get("flowchart_steps", "N/A"))

                with tab5:
                    st.markdown("### Suggestions")
                    st.info(parsed.get("suggestions", "N/A"))

                # JSON download
                st.download_button(
                    "📥 Download JSON Docs",
                    json.dumps(parsed, indent=2).encode(),
                    "documentation.json",
                    "application/json",
                )
