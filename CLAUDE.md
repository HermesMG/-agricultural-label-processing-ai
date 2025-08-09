# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This repository contains a collection of Jupyter notebooks designed for computer vision and optical character recognition (OCR) tasks, specifically focused on processing post-it note images. The project is primarily developed in Google Colab environment and centers around image text extraction and Excel file generation workflows.

## Key Technologies and Libraries

The codebase uses the following main libraries and technologies:
- **OpenAI API (GPT-4o)**: Primary AI service for advanced image analysis and structured text extraction
- **EasyOCR**: Alternative OCR library for text extraction from images
- **pandas**: Data manipulation and Excel file generation
- **OpenCV (opencv-python-headless)**: Image processing
- **Pillow**: Image handling and manipulation
- **base64**: Image encoding for API transmission
- **Google Colab**: Development environment with Google Drive integration
- **matplotlib**: For image visualization and plotting
- **tqdm**: Progress indicators for batch processing
- **json**: JSON parsing and validation

## Development Environment

This project is designed to run in **Google Colab** with Google Drive integration. Key setup requirements:
- Mount Google Drive: `from google.colab import drive; drive.mount('/content/drive')`
- Install dependencies: `!pip install pillow opencv-python-headless`
- EasyOCR is typically pre-installed in Colab but may need explicit installation

## Common Development Tasks

### Setting up the Environment
```python
from google.colab import drive
drive.mount('/content/drive')

# Install required packages
!pip install openai pillow pandas tqdm opencv-python-headless

# Setup OpenAI API
import openai
openai.api_key = "your-api-key-here"
```

### OpenAI API Integration Workflow
The primary workflow uses OpenAI's GPT-4o model for advanced image analysis:

1. **Image Encoding**: Convert images to base64 format for API transmission
2. **API Call**: Send encoded image to GPT-4o with structured prompts
3. **JSON Response**: Parse structured JSON responses containing extracted data
4. **Data Validation**: Validate and post-process extracted information
5. **Excel Export**: Generate comprehensive Excel files with results

### Key Functions

#### `extraer_etiqueta_gpt(image_path)`
Main function that:
- Encodes image to base64
- Sends to OpenAI API with specific prompt for agricultural label analysis
- Returns structured JSON with fields like dates, treatments, repetitions
- Handles API errors gracefully

#### `encode_image(image_path)`
Utility function to convert images to base64 format required by OpenAI API

#### `extraer_json_de_comentario(comentario)`
Parses JSON data from API responses, with fallback handling

### Alternative: EasyOCR Workflow
For basic OCR without AI analysis:
1. Reading image files from Google Drive directories
2. Using EasyOCR to extract raw text from images
3. Processing extracted text with regex to identify dates and patterns
4. Generating Excel files with extracted information

### Working with Image Batches
The notebooks are designed to process batches of images (primarily JPG format) and organize the extracted data into structured Excel outputs.

## File Structure and Purpose

- **Jupyter Notebooks (.ipynb)**: Each notebook serves a specific purpose:
  - Image processing and OCR text extraction
  - Excel file generation from image lists
  - Date pattern recognition in extracted text
  - Image file organization and batch processing
- **Excel files (.xlsx)**: Generated outputs containing processed data from images

## Data Processing Patterns

The codebase follows these common patterns:
1. **OpenAI API Integration**: Primary method using GPT-4o for intelligent image analysis
2. **Image Path Management**: Working with Google Drive paths (`/content/drive/MyDrive/...`)
3. **Base64 Encoding**: Converting images for API transmission
4. **JSON Processing**: Parsing structured responses from OpenAI API
5. **Data Validation**: Post-processing and normalizing extracted data
6. **Comparison Analysis**: Comparing AI results against ground truth data
7. **Text Pattern Recognition**: Using regex for data normalization (dates, repetitions)
8. **DataFrame Operations**: Creating pandas DataFrames for data organization
9. **Excel Export**: Systematic export of processed data to Excel format with separate validation files

## Google Drive Integration

All file operations assume Google Drive is mounted and accessible. Image directories and output files are typically stored in:
- Source images: `/content/drive/MyDrive/[folder_name]`
- Output Excel files: `/content/drive/MyDrive/[output_name].xlsx`

## API Configuration and Security

### OpenAI API Setup
- **Model**: GPT-4o (multimodal model supporting image analysis)
- **API Key**: Stored in variable `mi_api_key` (should be secured in production)
- **Max Tokens**: Typically configured for concise JSON responses
- **Error Handling**: Comprehensive try-catch blocks for API failures

### GPU Usage
The notebooks are configured to use GPU acceleration when available in Colab for EasyOCR processing (fallback method). EasyOCR reader initialization: `reader = easyocr.Reader(['en'], gpu=True)`

## Output Files Structure

The project generates several types of Excel outputs:
- **Main Results**: `ChatGPT_API_etiquetas_procesadas_FINAL_PROD_*.xlsx`
- **Ground Truth Comparison**: `DOC2JSON dos82_en_adelante.xlsx`
- **Validation Files**: Separate files for records requiring manual review
- **Directory**: `/content/drive/MyDrive/2025 07 24 Lectura post-it repositorio/Salida del gpt Documentos a JSON/`

## Agricultural Label Processing

The system is specifically designed for agricultural research labels containing:
- **Dates**: Various formats (DD/MM/YY, DD-MM-YY, etc.)
- **Treatments**: Chemical treatment codes and names
- **Repetitions**: R1, R2, etc.
- **Plot Numbers**: NN field for plot identification
- **Comments**: Additional notes and observations

The OpenAI integration provides superior accuracy in understanding context and extracting structured data from handwritten agricultural labels compared to traditional OCR methods.