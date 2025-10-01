# AI SEO Optimizer

A powerful Python FastAPI web application that generates optimized video titles, SEO-rich descriptions, and trending keywords for YouTube content creators using AI.

## Features

- 🎯 **5 Optimized Video Titles** - AI-generated titles that grab attention and rank better
- 📊 **SEO-Rich Description** - Keyword-optimized description (150-200 words) that drives engagement
- 🔑 **Trending Keywords** - 10-20 researched keywords from YouTube Data API and Google Trends
- #️⃣ **Hashtags** - Relevant hashtags to increase discoverability
- 📥 **Download Package** - Export all SEO content as a .txt file
- 📄 **Transcript Upload** - Support for video transcript uploads

## Tech Stack

- **Backend**: Python, FastAPI
- **Frontend**: Jinja2 templates, HTML5, CSS3
- **APIs**: 
  - OpenAI GPT API (for content generation)
  - YouTube Data API v3 (for trending keywords)
  - Google Trends (pytrends) (for trend analysis)
- **Server**: Uvicorn (ASGI server)

## Installation

### Prerequisites

- Python 3.8 or higher
- API Keys:
  - OpenAI API key
  - YouTube Data API key (optional but recommended)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/b2thejamin/AI-SEO-Optimizer.git
   cd AI-SEO-Optimizer
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API keys**
   
   Copy the example config file and add your API keys:
   ```bash
   cp config.example.py config.py
   ```
   
   Edit `config.py` and add your API keys:
   ```python
   OPENAI_API_KEY = "your-openai-api-key-here"
   YOUTUBE_API_KEY = "your-youtube-api-key-here"
   ```

   Alternatively, you can set environment variables:
   ```bash
   export OPENAI_API_KEY="your-openai-api-key"
   export YOUTUBE_API_KEY="your-youtube-api-key"
   ```

## Getting API Keys

### OpenAI API Key (Required)
1. Visit [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Go to API Keys section
4. Create a new API key

### YouTube Data API Key (Optional)
1. Visit [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable YouTube Data API v3
4. Create credentials (API Key)
5. Copy the API key

## Usage

### Running the Application

Start the FastAPI server:
```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload
```

The application will be available at: **http://localhost:8000**

### Using the Web Interface

1. **Open your browser** and navigate to `http://localhost:8000`
2. **Enter a video title or topic** in the input field
   - OR -
3. **Upload a video transcript** (.txt file)
4. **Click "Generate SEO Content"**
5. **View your results** including:
   - 5 optimized video titles
   - SEO-rich description
   - Keywords and hashtags
6. **Download the SEO package** as a .txt file

## Project Structure

```
AI-SEO-Optimizer/
│
├── main.py                 # FastAPI application entry point
├── config.example.py       # Example configuration file
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
│
├── services/              # Service layer
│   ├── __init__.py
│   ├── youtube_service.py    # YouTube Data API integration
│   ├── trends_service.py     # Google Trends integration
│   ├── openai_service.py     # OpenAI GPT integration
│   └── file_service.py       # File generation service
│
├── templates/             # Jinja2 HTML templates
│   ├── index.html           # Home page
│   └── results.html         # Results page
│
└── static/                # Static files
    └── css/
        └── style.css        # Stylesheet

```

## API Endpoints

### `GET /`
Renders the home page with the input form.

### `POST /generate`
Generates SEO content based on provided video title or transcript.

**Form Parameters:**
- `video_title` (optional): Video title or topic
- `transcript_file` (optional): Uploaded transcript file (.txt)

**Returns:** HTML page with generated SEO content

### `GET /download/{filename}`
Downloads the generated SEO package as a .txt file.

## Features in Detail

### 1. Trending Keywords Fetching
- **YouTube Data API**: Searches for related videos and extracts relevant keywords from titles and descriptions
- **Google Trends**: Analyzes trending search queries related to your topic

### 2. AI Content Generation
- Uses OpenAI's GPT-3.5-turbo model
- Generates contextually relevant and SEO-optimized content
- Incorporates trending keywords naturally
- Creates engaging, clickable titles

### 3. SEO Package Export
- All generated content in a well-formatted .txt file
- Easy to copy and use in YouTube Studio
- Includes all titles, description, keywords, and hashtags

## Troubleshooting

### Error: "OpenAI API key not configured"
- Make sure you've created `config.py` with your API key
- Or set the `OPENAI_API_KEY` environment variable

### Error: "YouTube API error"
- Check that your YouTube API key is valid
- Ensure the YouTube Data API v3 is enabled in Google Cloud Console
- Note: The app will still work without YouTube API, using Google Trends only

### Google Trends rate limiting
- The app includes automatic delays to prevent rate limiting
- If you encounter issues, wait a few minutes before making more requests

## Development

### Running in Development Mode
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Adding New Features
The codebase is modular with separate services for each API integration. To add new features:
1. Create a new service in the `services/` directory
2. Import and use it in `main.py`
3. Update templates as needed

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Acknowledgments

- OpenAI for GPT API
- Google for YouTube Data API and Trends
- FastAPI framework
- The Python community

## Support

For issues, questions, or suggestions, please open an issue on GitHub.

---

Built with ❤️ for content creators