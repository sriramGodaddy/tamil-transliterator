# Tamil Script Transliterator 🔤

A web application that uses Claude's vision API to extract Tamil script from images and transliterate (not translate) it into English phonetic script.

## Features

- 📤 Upload images in JPG, PNG, GIF, or WEBP format
- 🔍 Automatic Tamil script detection and extraction using Claude Opus 4.6
- 🔤 Phonetic transliteration to Roman/English script
- 📥 Download transliterated text as a .txt file
- 💻 Clean, user-friendly interface built with Streamlit

## What is Transliteration?

**Transliteration** converts Tamil characters into their phonetic Roman script equivalents.

**Example:**
- Tamil script: வணக்கம்
- **Transliteration**: vanakkam (phonetic)
- **Translation**: hello/greetings (meaning)

This app provides **transliteration**, not translation.

## Prerequisites

- Python 3.8 or higher
- Anthropic API key ([Get one here](https://console.anthropic.com/))

## Installation

### Windows (Quick Setup)

1. **Install Python 3.8+** from [python.org](https://www.python.org/downloads/) — check **"Add Python to PATH"** during installation
2. **Clone or download this repository**
3. **Double-click `setup.bat`** — this creates a virtual environment and installs dependencies
4. **Edit the `.env` file** with your Anthropic API key
5. **Double-click `run.bat`** to start the app

### macOS / Linux

1. **Clone or download this repository**

2. **Navigate to the project directory**
   ```bash
   cd tamil-transliterator
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your API key**

   Create a `.env` file or set the environment variable:

   ```bash
   export ANTHROPIC_API_KEY="your_api_key_here"
   ```

## Usage

### Windows
- Double-click **`run.bat`** to start the application
- The app opens automatically at `http://localhost:8501`
- Press `Ctrl+C` in the terminal to stop

### macOS / Linux
1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser** at `http://localhost:8501`

### Using the App
   - Click "Browse files" to upload an image with Tamil script
   - Click "Transliterate" to process the image
   - View the transliterated text in the right panel
   - Click "Download as Text File" to save the result

## Supported Image Formats

- JPG / JPEG
- PNG
- GIF
- WEBP

## Tips for Best Results

- Use clear, high-resolution images
- Ensure good lighting and contrast in the image
- Avoid blurry or distorted text
- Printed text typically works better than handwritten text

## Project Structure

```
tamil-transliterator/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment file
├── setup.bat           # Windows setup script
├── run.bat             # Windows launch script
└── README.md           # This file
```

## Technology Stack

- **[Anthropic Claude API](https://www.anthropic.com/)** - Claude Opus 4.6 with vision capabilities
- **[Streamlit](https://streamlit.io/)** - Web application framework
- **Python 3.8+** - Programming language

## API Costs

This app uses the Claude Opus 4.6 model:
- Input: $5.00 per million tokens
- Output: $25.00 per million tokens

Images are counted as input tokens. A typical transliteration request should cost less than $0.01.

## Privacy & Security

- Images are processed through Anthropic's API
- Your API key should be kept secure and never committed to version control
- Refer to [Anthropic's privacy policy](https://www.anthropic.com/privacy) for data handling details

## Troubleshooting

### "ANTHROPIC_API_KEY environment variable not set"
- Make sure you've set the `ANTHROPIC_API_KEY` environment variable
- Check that the API key is valid

### App doesn't start
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check that you're using Python 3.8 or higher: `python --version`

### Image upload fails
- Verify the image format is supported (JPG, PNG, GIF, WEBP)
- Check the image file isn't corrupted
- Try with a smaller image (< 5MB recommended)

## License

This project is provided as-is for educational and personal use.

## Contributing

Feel free to fork this project and customize it for your needs!

## Acknowledgments

- Built with [Claude](https://www.anthropic.com/claude) by Anthropic
- UI powered by [Streamlit](https://streamlit.io/)
