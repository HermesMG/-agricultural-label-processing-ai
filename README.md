# Agricultural Label Processing with OpenAI GPT-4o

This repository contains Jupyter notebooks for processing agricultural research labels using advanced AI image analysis. The system combines OpenAI's GPT-4o multimodal capabilities with traditional OCR methods to extract structured data from handwritten labels on post-it notes.

## 🚨 Security Notice

**This repository contains notebooks that require OpenAI API keys. Never commit actual API keys to version control.**

## 🛠️ Setup

### Prerequisites
- Google Colab account
- OpenAI API key
- Google Drive access

### Installation
```python
# Run in Google Colab
!pip install openai pillow pandas tqdm opencv-python-headless

# Mount Google Drive
from google.colab import drive
drive.mount('/content/drive')

# Set up OpenAI API (DO NOT commit actual keys)
import openai
openai.api_key = "your-openai-api-key-here"  # Replace with your actual key
```

## 📋 Features

- **Advanced Image Analysis**: Uses GPT-4o for intelligent interpretation of handwritten labels
- **Structured Data Extraction**: Automatically extracts dates, treatments, repetitions, plot numbers
- **Data Validation**: Compares AI results against ground truth data
- **Excel Export**: Generates comprehensive Excel reports
- **Error Handling**: Robust API error management
- **Batch Processing**: Handles multiple images with progress tracking

## 🔧 Core Functions

### `extraer_etiqueta_gpt(image_path)`
Main function that processes agricultural labels:
- Encodes images to base64 format
- Sends to OpenAI GPT-4o with specialized prompts
- Returns structured JSON with extracted data
- Handles API errors gracefully

### `encode_image(image_path)`
Utility function for image encoding required by OpenAI API

### `extraer_json_de_comentario(comentario)`
Parses JSON data from API responses with fallback handling

## 📊 Data Processing

The system extracts:
- **Dates**: Various formats (DD/MM/YY, DD-MM-YY, etc.)
- **Treatments**: Chemical treatment codes and names  
- **Repetitions**: R1, R2, etc.
- **Plot Numbers**: NN field for plot identification
- **Comments**: Additional notes and observations

## 📁 File Structure

- **Jupyter Notebooks (.ipynb)**: Main processing workflows
- **Excel files (.xlsx)**: Generated outputs (not committed to repo)
- **CLAUDE.md**: Development guidance for Claude Code
- **README.md**: This documentation

## 🔐 Security Best Practices

1. **Never commit API keys** - Use environment variables or secure vaults
2. **Revoke exposed keys immediately** if accidentally committed
3. **Use .gitignore** to exclude sensitive files
4. **Review commits** before pushing to ensure no sensitive data

## 🚀 Usage

1. Open notebooks in Google Colab
2. Mount Google Drive and install dependencies  
3. Set your OpenAI API key (securely)
4. Configure image source and output directories
5. Run the processing workflow
6. Review generated Excel reports

## 📈 Performance

The OpenAI GPT-4o integration provides superior accuracy compared to traditional OCR methods, especially for:
- Handwritten text recognition
- Context understanding
- Structured data extraction
- Multi-format date parsing

## 🤝 Contributing

When contributing:
- Never commit API keys or sensitive data
- Test with sample images before processing full datasets
- Update documentation for new features
- Follow existing code patterns and naming conventions

## ⚠️ Important Notes

- Designed for Google Colab environment
- Requires Google Drive integration for file access
- API usage incurs costs - monitor your OpenAI usage
- Process images in batches to manage API rate limits
- Keep backups of important data before processing