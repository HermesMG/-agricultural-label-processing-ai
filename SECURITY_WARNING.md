# ⚠️ SECURITY WARNING

## Before Using These Notebooks

**CRITICAL**: The original notebooks contain exposed API keys that have been identified and need to be secured.

### What You Need To Do:

1. **Revoke the exposed OpenAI API key** in your OpenAI dashboard immediately
2. **Generate a new API key** 
3. **Use the secure setup method** provided in `setup_api_key.py`

### Secure Setup Process:

```python
# Instead of hardcoding API keys, use:
from setup_api_key import setup_openai_api
setup_openai_api()
```

### Environment Variable Method (Recommended):

```bash
# Set environment variable (preferred method)
export OPENAI_API_KEY="your-new-api-key-here"
```

### Original Notebook Status:

- `Lectura etiquetas y registro en excel_Clari.ipynb` - ❌ CONTAINS EXPOSED API KEY
- Other notebooks - ✅ Safe to use

### Next Steps:

1. Clean the notebook manually by replacing the hardcoded API key with the secure setup
2. Use environment variables or the setup script for API key management
3. Never commit actual API keys to version control

## Files Not Committed to Repository:

The following types of files are excluded from this repository for security:
- Any files containing API keys
- Large data files (.xlsx, .jpg, etc.)
- Output directories
- Temporary files

See `.gitignore` for complete list of excluded files.