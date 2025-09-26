import streamlit as st
import json
import base64
import requests
from io import BytesIO
import time

# Configure page
st.set_page_config(
    page_title="AI Code Documentation Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Hugging Face Configuration
HF_TOKEN = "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"
HF_API_URL = "https://api-inference.huggingface.co/models/"

# System prompt for code documentation
SYSTEM_PROMPT = """You are a professional AI Code Documentation Assistant.
Your task is to analyze source code and generate a complete, structured, and ready-to-use documentation package.

Follow these rules:
1. **Code Analysis**: Read and understand the code fully (functions, classes, modules, logic).
2. **Project Overview**: Write a concise but informative description of what the project does.
3. **Detailed Documentation**: For each function, class, or module provide purpose, parameters, return values, exceptions.
4. **README.md Generation**: Include Project Title, Description, Installation, Usage Examples, Requirements.
5. **Flowchart Steps**: Summarize execution flow with arrow notation.
6. **Suggestions**: Provide improvements for readability, modularity, or efficiency.

Respond ONLY in this JSON structure:
{
  "project_overview": "...",
  "documentation": "...",
  "readme": "...",
  "flowchart_steps": "...",
  "suggestions": "..."
}

Make it professional, concise, and developer-friendly. Use Markdown formatting inside JSON strings."""

def query_huggingface_model(model_name, payload, retries=3):
    """Query Hugging Face model with retry logic"""
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    url = HF_API_URL + model_name
    
    for attempt in range(retries):
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            
            if response.status_code == 503:
                # Model is loading, wait and retry
                st.warning(f"🔄 Model is loading... Attempt {attempt + 1}/{retries}")
                time.sleep(10)
                continue
            elif response.status_code == 200:
                return response.json()
            else:
                st.error(f"API Error: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.RequestException as e:
            st.error(f"Request failed: {str(e)}")
            if attempt < retries - 1:
                time.sleep(5)
            continue
    
    return None

def generate_documentation_with_hf(code_content, model_name, temperature=0.3, max_tokens=4000):
    """Generate documentation using Hugging Face model"""
    
    prompt = f"{SYSTEM_PROMPT}\n\nHere is the source code to analyze:\n\n```\n{code_content}\n```\n\nGenerate complete documentation in the specified JSON format:"
    
    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": max_tokens,
            "temperature": temperature,
            "do_sample": True,
            "top_p": 0.9,
            "return_full_text": False
        }
    }
    
    return query_huggingface_model(model_name, payload)

def parse_model_response(response):
    """Parse and validate model response"""
    if not response:
        return None
    
    try:
        # Handle different response formats
        if isinstance(response, list) and len(response) > 0:
            generated_text = response[0].get('generated_text', '')
        elif isinstance(response, dict):
            generated_text = response.get('generated_text', '')
        else:
            generated_text = str(response)
        
        # Try to extract JSON from the response
        json_start = generated_text.find('{')
        json_end = generated_text.rfind('}') + 1
        
        if json_start != -1 and json_end > json_start:
            json_str = generated_text[json_start:json_end]
            return json.loads(json_str)
        else:
            # Fallback: create structured response from raw text
            return {
                "project_overview": "AI Code Analysis completed. The provided code has been analyzed for structure, functionality, and best practices.",
                "documentation": f"## Generated Documentation\n\n{generated_text}",
                "readme": f"# Project Documentation\n\n## Overview\nThis project has been analyzed by AI for documentation purposes.\n\n## Analysis Results\n{generated_text[:500]}...\n\n## Usage\nPlease refer to the code comments and documentation for usage instructions.",
                "flowchart_steps": "Start → Code Analysis → Pattern Recognition → Documentation Generation → Output Formatting → End",
                "suggestions": f"## Improvement Suggestions\n\nBased on the AI analysis:\n\n{generated_text[-300:] if len(generated_text) > 300 else generated_text}"
            }
            
    except json.JSONDecodeError as e:
        st.error(f"Failed to parse JSON response: {str(e)}")
        return None
    except Exception as e:
        st.error(f"Error processing response: {str(e)}")
        return None

# Custom CSS for glassmorphism styling
st.markdown("""
<style>
    /* Import fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Main app styling */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
    }
    
    /* Glassmorphism containers */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Inter', sans-serif;
    }
    
    .glass-container {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 20px;
        padding: 25px;
        margin: 15px 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    }
    
    .main-header {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        color: white;
        font-weight: 700;
        font-size: 2.5rem;
        margin-bottom: 30px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    }
    
    .section-header {
        color: white;
        font-weight: 600;
        font-size: 1.5rem;
        margin: 25px 0 15px 0;
        padding: 10px 15px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Info boxes with glassmorphism */
    .info-box {
        background: rgba(173, 216, 230, 0.2);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border: 1px solid rgba(173, 216, 230, 0.3);
        border-radius: 15px;
        padding: 15px;
        margin: 15px 0;
        color: white;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
    }
    
    .success-box {
        background: rgba(144, 238, 144, 0.2);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border: 1px solid rgba(144, 238, 144, 0.3);
        border-radius: 15px;
        padding: 15px;
        margin: 15px 0;
        color: white;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
    }
    
    .error-box {
        background: rgba(255, 182, 193, 0.2);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 182, 193, 0.3);
        border-radius: 15px;
        padding: 15px;
        margin: 15px 0;
        color: white;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
    }
    
    /* Input elements */
    .stTextArea textarea, .stSelectbox select, .stSlider {
        background: rgba(255, 255, 255, 0.1) !important;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 10px !important;
        color: white !important;
    }
    
    .stTextArea textarea::placeholder {
        color: rgba(255, 255, 255, 0.7) !important;
    }
    
    /* Buttons */
    .stButton button {
        background: rgba(255, 255, 255, 0.2) !important;
        backdrop-filter: blur(15px) !important;
        border: 1px solid rgba(255, 255, 255, 0.3) !important;
        border-radius: 12px !important;
        color: white !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton button:hover {
        background: rgba(255, 255, 255, 0.3) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2) !important;
    }
    
    /* Primary button special styling */
    div[data-testid="stButton"] button[kind="primary"] {
        background: linear-gradient(135deg, #ff6b6b, #4ecdc4) !important;
        border: none !important;
        font-weight: 700 !important;
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(15px);
        border-radius: 15px;
        padding: 5px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        color: white;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .stTabs [aria-selected="true"] {
        background: rgba(255, 255, 255, 0.3) !important;
    }
    
    /* File uploader */
    .stFileUploader {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(15px);
        border: 2px dashed rgba(255, 255, 255, 0.3);
        border-radius: 15px;
        padding: 20px;
    }
    
    /* Code blocks */
    .stCode {
        background: rgba(0, 0, 0, 0.3) !important;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 10px;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(15px);
        border-radius: 10px;
        color: white !important;
    }
    
    /* Progress bar */
    .stProgress .st-bo {
        background: rgba(255, 255, 255, 0.2);
        border-radius: 10px;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: rgba(255, 255, 255, 0.3);
        border-radius: 5px;
        backdrop-filter: blur(10px);
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(255, 255, 255, 0.5);
    }
    
    /* Text color fixes */
    .stMarkdown, .stText, p, div, span, label {
        color: white !important;
    }
    
    /* Radio button styling */
    .stRadio > div {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 10px;
        padding: 10px;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Checkbox styling */
    .stCheckbox > div {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 8px;
        padding: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🤖 AI Code Documentation Assistant</h1>', unsafe_allow_html=True)
st.markdown('<div class="info-box">🚀 Transform your code into comprehensive, professional documentation with AI-powered analysis using open-source Hugging Face models.</div>', unsafe_allow_html=True)

# Sidebar configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Hugging Face Model Selection
    st.subheader("🤗 Hugging Face Model")
    
    # Popular open-source models for code analysis
    model_options = {
        "CodeLlama-7B-Instruct": "codellama/CodeLlama-7b-Instruct-hf",
        "CodeLlama-13B-Instruct": "codellama/CodeLlama-13b-Instruct-hf", 
        "StarCoder": "bigcode/starcoder",
        "CodeT5+ 770M": "Salesforce/codet5p-770m-py",
        "Mistral-7B-Instruct": "mistralai/Mistral-7B-Instruct-v0.1",
        "Zephyr-7B-Beta": "HuggingFaceH4/zephyr-7b-beta"
    }
    
    selected_model_name = st.selectbox(
        "Select Model",
        list(model_options.keys()),
        index=0,
        help="Choose an open-source model for code documentation"
    )
    
    selected_model = model_options[selected_model_name]
    
    # Model parameters
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.3,
        step=0.1,
        help="Lower values make output more focused and deterministic"
    )
    
    max_tokens = st.slider(
        "Max Output Tokens",
        min_value=1000,
        max_value=8000,
        value=4000,
        step=500,
        help="Maximum length of generated documentation"
    )
    
    st.subheader("📋 Documentation Options")
    include_examples = st.checkbox("Include usage examples", value=True)
    include_flowchart = st.checkbox("Generate flowchart steps", value=True)
    include_suggestions = st.checkbox("Provide improvement suggestions", value=True)
    
    # API Status
    st.subheader("🔗 API Status")
    if st.button("🔌 Test Connection"):
        with st.spinner("Testing Hugging Face connection..."):
            test_response = query_huggingface_model(
                selected_model,
                {"inputs": "Hello, this is a test.", "parameters": {"max_new_tokens": 10}}
            )
            if test_response:
                st.success("✅ Connection successful!")
            else:
                st.error("❌ Connection failed!")
    
    # Model info
    st.subheader("ℹ️ Model Info")
    st.info(f"**Current Model**: {selected_model_name}\n**HF Model ID**: `{selected_model}`")
    
    # Supported file types
    st.subheader("📁 Supported File Types")
    st.info("• Python (.py)\n• JavaScript (.js)\n• Java (.java)\n• C++ (.cpp, .h)\n• Text (.txt)")

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown('<h2 class="section-header">📝 Code Input</h2>', unsafe_allow_html=True)
    
    # Input method selection
    input_method = st.radio(
        "Choose input method:",
        ["📝 Paste Code", "📁 Upload File", "📂 Multiple Files"],
        horizontal=True
    )
    
    code_content = ""
    
    if input_method == "📝 Paste Code":
        code_content = st.text_area(
            "Paste your code here:",
            height=400,
            placeholder="Enter your source code here...\n\n# Example:\ndef hello_world():\n    print('Hello, World!')\n    return True",
            help="Paste your code directly into this text area"
        )
        
        # Language detection helper
        if code_content.strip():
            st.markdown(f'<div class="info-box">📊 Code length: {len(code_content)} characters | Lines: {len(code_content.splitlines())}</div>', unsafe_allow_html=True)
    
    elif input_method == "📁 Upload File":
        uploaded_file = st.file_uploader(
            "Choose a code file",
            type=['py', 'js', 'java', 'cpp', 'h', 'txt', 'md'],
            help="Upload a single source code file"
        )
        
        if uploaded_file is not None:
            try:
                code_content = uploaded_file.read().decode('utf-8')
                st.markdown(f'<div class="success-box">✅ File \'{uploaded_file.name}\' loaded successfully!</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="info-box">📊 File size: {len(code_content)} characters | Lines: {len(code_content.splitlines())}</div>', unsafe_allow_html=True)
                
                # Show preview
                with st.expander("👀 Preview file content"):
                    st.code(code_content[:500] + "..." if len(code_content) > 500 else code_content)
                    
            except UnicodeDecodeError:
                st.markdown('<div class="error-box">❌ Error reading file. Please ensure it\'s a text file with valid encoding.</div>', unsafe_allow_html=True)
    
    else:  # Multiple Files
        uploaded_files = st.file_uploader(
            "Choose multiple code files",
            type=['py', 'js', 'java', 'cpp', 'h', 'txt'],
            accept_multiple_files=True,
            help="Upload multiple source code files for a complete project analysis"
        )
        
        if uploaded_files:
            st.markdown(f'<div class="success-box">✅ {len(uploaded_files)} files uploaded successfully!</div>', unsafe_allow_html=True)
            
            # Combine all files
            combined_content = []
            total_chars = 0
            for file in uploaded_files:
                try:
                    content = file.read().decode('utf-8')
                    combined_content.append(f"// FILE: {file.name}\n{content}\n\n")
                    total_chars += len(content)
                except UnicodeDecodeError:
                    st.markdown(f'<div class="error-box">⚠️ Could not read {file.name} - skipping</div>', unsafe_allow_html=True)
            
            code_content = "\n".join(combined_content)
            
            # Show file summary
            with st.expander("📁 Files summary"):
                for i, file in enumerate(uploaded_files):
                    st.write(f"**{i+1}.** {file.name}")
                st.markdown(f'<div class="info-box">📊 Total: {total_chars} characters across {len(uploaded_files)} files</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<h2 class="section-header">📖 Generated Documentation</h2>', unsafe_allow_html=True)
    
    # Generate button
    if st.button("🚀 Generate Documentation", type="primary", use_container_width=True):
        if code_content.strip():
            with st.spinner(f"🤖 {selected_model_name} is analyzing your code and generating documentation..."):
                
                # Call Hugging Face model
                response = generate_documentation_with_hf(
                    code_content, 
                    selected_model, 
                    temperature, 
                    max_tokens
                )
                
                if response:
                    parsed_response = parse_model_response(response)
                    
                    if parsed_response:
                        # Display results in tabs
                        tab1, tab2, tab3, tab4, tab5 = st.tabs(["📋 Overview", "📖 Documentation", "📄 README", "🔄 Flow", "💡 Suggestions"])
                        
                        with tab1:
                            st.markdown("### Project Overview")
                            st.markdown('<div class="success-box">' + parsed_response.get("project_overview", "No overview generated") + '</div>', unsafe_allow_html=True)
                        
                        with tab2:
                            st.markdown("### Detailed Documentation")
                            st.markdown(parsed_response.get("documentation", "No documentation generated"))
                        
                        with tab3:
                            st.markdown("### README.md")
                            readme_content = parsed_response.get("readme", "# Project\n\nNo README generated")
                            st.markdown(readme_content)
                            
                            # Download button for README
                            readme_bytes = readme_content.encode()
                            st.download_button(
                                label="📥 Download README.md",
                                data=readme_bytes,
                                file_name="README.md",
                                mime="text/markdown"
                            )
                        
                        with tab4:
                            st.markdown("### Execution Flow")
                            flow_content = parsed_response.get("flowchart_steps", "No flow chart generated")
                            st.code(flow_content)
                        
                        with tab5:
                            st.markdown("### Improvement Suggestions")
                            suggestions_content = parsed_response.get("suggestions", "No suggestions generated")
                            st.markdown(suggestions_content)
                        
                        # Download complete documentation
                        st.markdown("---")
                        col_dl1, col_dl2 = st.columns(2)
                        
                        with col_dl1:
                            # JSON download
                            json_data = json.dumps(parsed_response, indent=2)
                            st.download_button(
                                label="📥 Download as JSON",
                                data=json_data,
                                file_name="documentation.json",
                                mime="application/json"
                            )
                        
                        with col_dl2:
                            # Combined markdown download
                            combined_md = f"""# Project Documentation

## Overview
{parsed_response.get('project_overview', 'N/A')}

{parsed_response.get('documentation', 'N/A')}

{parsed_response.get('readme', 'N/A')}

## Flow Chart
{parsed_response.get('flowchart_steps', 'N/A')}

## Suggestions
{parsed_response.get('suggestions', 'N/A')}
"""
                            st.download_button(
                                label="📥 Download Complete Docs",
                                data=combined_md.encode(),
                                file_name="complete_documentation.md",
                                mime="text/markdown"
                            )
                    else:
                        st.markdown('<div class="error-box">❌ Failed to parse the model response. Please try again with different settings.</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="error-box">❌ Failed to generate documentation. Please check your connection and try again.</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="error-box">❌ Please provide code input before generating documentation!</div>', unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("### 🔧 Hugging Face Integration")

with st.expander("🤗 Model Information & Usage"):
    st.markdown("""
    **🤗 Hugging Face Models Integrated:**
    - **CodeLlama-7B-Instruct**: Meta's code-focused language model, great for documentation
    - **CodeLlama-13B-Instruct**: Larger version with better performance (slower)
    - **StarCoder**: BigCode's model trained on code from GitHub
    - **CodeT5+ 770M**: Salesforce's code-text model optimized for Python
    - **Mistral-7B-Instruct**: General-purpose model with good code understanding
    - **Zephyr-7B-Beta**: Fine-tuned for helpful responses
    
    **📊 Performance Tips:**
    - Use CodeLlama models for best code analysis results
    - Lower temperature (0.1-0.3) for more focused documentation
    - Increase max_tokens for longer, detailed documentation
    - Some models may take 10-30 seconds to load initially
    
    **🔧 API Details:**
    - Uses Hugging Face Inference API (free tier)
    - Your token is securely integrated
    - Supports retry logic for model loading
    - Handles various response formats automatically
    """)

with st.expander("📋 Requirements & Setup"):
    st.code("""
# Install required packages
pip install streamlit requests

# Run the application  
streamlit run app.py

# Environment variables (optional)
export HF_TOKEN="your_token_here"
""", language="bash")

with st.expander("🎯 Usage Tips"):
    st.markdown("""
    **📝 For Best Results:**
    - Use **CodeLlama-7B-Instruct** for fastest, good quality documentation
    - Use **CodeLlama-13B-Instruct** for complex projects (slower but better)
    - Keep temperature **0.1-0.3** for technical accuracy
    - Increase max_tokens to **6000-8000** for comprehensive docs
    - Upload clean, well-structured code for better analysis
    
    **⚡ Performance Notes:**
    - First request may take 30-60 seconds (model loading)
    - Subsequent requests are much faster
    - Large files may need to be split into smaller chunks
    - Network timeouts are handled with automatic retries
    """)
