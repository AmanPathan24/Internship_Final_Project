# 🤖 AI Code Documentation Assistant

> Transform your code into comprehensive, professional documentation using open-source AI models from Hugging Face

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Hugging Face](https://img.shields.io/badge/🤗%20Hugging%20Face-FFD21E?style=for-the-badge&logoColor=black)

## 🌟 Features

- **🤗 Multiple AI Models**: CodeLlama, StarCoder, Mistral, and more
- **📁 Multi-Format Support**: Python, JavaScript, Java, C++, and text files
- **📊 Batch Processing**: Upload multiple files for complete project analysis
- **📖 Comprehensive Output**: Project overview, detailed docs, README, flowcharts, and suggestions
- **💾 Export Options**: Download as JSON, Markdown, or individual files
- **🎨 Modern UI**: Glassmorphism design with intuitive interface
- **⚡ Real-time Processing**: Live code analysis with progress indicators

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Hugging Face account with API token
- Internet connection for API calls

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/ai-code-documentation-assistant.git
   cd ai-code-documentation-assistant
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your Hugging Face token**

   - Get your token from [Hugging Face Settings](https://huggingface.co/settings/tokens)
   - Either:
     - Replace the token directly in the code
     - Set as environment variable: `export HF_TOKEN="your_token_here"`

4. **Run the application**

   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8501`

## 📖 Usage

### Basic Workflow

1. **Select AI Model** 📤

   - Choose from CodeLlama, StarCoder, Mistral, etc.
   - Adjust temperature and token limits

2. **Input Your Code** 📝

   - **Paste directly**: Copy-paste code into the text area
   - **Upload single file**: Drag & drop or browse for files
   - **Upload multiple files**: Analyze entire projects

3. **Generate Documentation** 🚀

   - Click "Generate Documentation"
   - Wait for AI analysis (10-30 seconds for first request)

4. **Review & Download** 📥
   - Browse generated documentation in tabs
   - Download README.md, JSON, or complete package

### Supported File Types

| Language   | Extensions    |
| ---------- | ------------- |
| Python     | `.py`         |
| JavaScript | `.js`         |
| Java       | `.java`       |
| C/C++      | `.cpp`, `.h`  |
| Text       | `.txt`, `.md` |

### Example Output Structure

```json
{
  "project_overview": "Brief description of the project's purpose and functionality",
  "documentation": "Detailed function/class documentation with parameters and return values",
  "readme": "Complete README.md content with installation and usage instructions",
  "flowchart_steps": "Step-by-step execution flow with arrows",
  "suggestions": "Code improvement recommendations and best practices"
}
```

## 🤖 Supported AI Models

| Model                      | Best For             | Speed    | Quality    |
| -------------------------- | -------------------- | -------- | ---------- |
| **CodeLlama-7B-Instruct**  | Code documentation   | ⚡⚡⚡   | ⭐⭐⭐⭐   |
| **CodeLlama-13B-Instruct** | Complex projects     | ⚡⚡     | ⭐⭐⭐⭐⭐ |
| **StarCoder**              | GitHub-style code    | ⚡⚡⚡   | ⭐⭐⭐⭐   |
| **CodeT5+ 770M**           | Python projects      | ⚡⚡⚡⚡ | ⭐⭐⭐     |
| **Mistral-7B-Instruct**    | General purpose      | ⚡⚡⚡   | ⭐⭐⭐⭐   |
| **Zephyr-7B-Beta**         | Helpful explanations | ⚡⚡⚡   | ⭐⭐⭐⭐   |

## 📁 Project Structure

```
ai-code-documentation-assistant/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── examples/             # Sample code files
│   ├── sample.py
│   ├── sample.js
│   └── sample.java
└── docs/                 # Generated documentation
    └── outputs/
```

## 🛠️ Configuration

### Environment Variables

```bash
# Optional: Set HF token as environment variable
export HF_TOKEN="hf_your_token_here"

# Optional: Configure default model
export DEFAULT_MODEL="codellama/CodeLlama-7b-Instruct-hf"
```

### Model Parameters

- **Temperature**: `0.1-0.3` for focused output, `0.4-0.7` for creative
- **Max Tokens**: `1000-8000` depending on code complexity
- **Top-p**: `0.9` (default, controls diversity)

## 🎨 UI Features

- **Glassmorphism Design**: Modern, translucent interface
- **Responsive Layout**: Works on desktop and mobile
- **Real-time Preview**: See file contents before processing
- **Progress Indicators**: Visual feedback during processing
- **Tabbed Output**: Organized documentation display
- **Export Options**: Multiple download formats

## 🔧 API Integration

The app uses Hugging Face Inference API with:

- **Automatic retries** for model loading
- **Error handling** for network issues
- **Response parsing** for different model formats
- **Rate limiting** respect for free tier
- **Timeout management** for long requests

## 📊 Performance Tips

1. **First-time Usage**: Models may take 10-30 seconds to load initially
2. **Best Models**: Use CodeLlama for code documentation
3. **Token Limits**: Increase for longer, detailed docs
4. **Temperature**: Lower values (0.1-0.3) for technical accuracy
5. **File Size**: Break large files into smaller chunks for better results

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run with hot reload
streamlit run app.py --logger.level debug
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🐛 Troubleshooting

### Common Issues

**Q: Model is loading forever**

- A: First request to a new model takes time. Wait 30-60 seconds.

**Q: API errors or failures**

- A: Check your Hugging Face token and internet connection.

**Q: Poor documentation quality**

- A: Try CodeLlama models with lower temperature (0.1-0.2).

**Q: Out of memory errors**

- A: Reduce max_tokens or split large files.

### Support

- 🐛 [Report Issues](https://github.com/yourusername/ai-code-documentation-assistant/issues)
- 💬 [Discussions](https://github.com/yourusername/ai-code-documentation-assistant/discussions)
- 📧 Email: your.email@example.com

## 🙏 Acknowledgments

- [Hugging Face](https://huggingface.co/) for providing excellent open-source models
- [Streamlit](https://streamlit.io/) for the amazing web framework
- [CodeLlama](https://github.com/facebookresearch/codellama) team at Meta
- Open-source community for continuous improvements

## 📈 Roadmap

- [ ] Support for more programming languages
- [ ] Local model integration (Ollama)
- [ ] Custom prompt templates
- [ ] Batch API processing
- [ ] Documentation templates
- [ ] Git integration
- [ ] VS Code extension

---

⭐ **Star this repository** if you found it helpful!

Made with ❤️ using Streamlit and Hugging Face
