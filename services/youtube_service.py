"""
YouTube Data API Service
Fetches trending keywords and related videos.
"""

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


def fetch_youtube_trends(query: str, api_key: str, max_results: int = 10) -> list:
    """
    Fetch trending keywords from YouTube Data API.
    
    Args:
        query: Search query
        api_key: YouTube Data API key
        max_results: Maximum number of results to fetch
    
    Returns:
        List of trending keywords
    """
    try:
        youtube = build('youtube', 'v3', developerKey=api_key)
        
        # Search for videos related to the query
        search_response = youtube.search().list(
            q=query,
            part='snippet',
            maxResults=max_results,
            order='relevance',
            type='video'
        ).execute()
        
        keywords = set()
        
        # Extract keywords from video titles and descriptions
        for item in search_response.get('items', []):
            snippet = item.get('snippet', {})
            title = snippet.get('title', '')
            description = snippet.get('description', '')
            
            # Simple keyword extraction (split by common separators)
            words = title.split() + description.split()
            # Filter out common words and keep longer words
            keywords.update([
                word.strip('.,!?[](){}":;').lower()
                for word in words
                if len(word) > 3 and word.isalnum()
            ])
        
        return list(keywords)[:20]  # Return top 20 keywords
    
    except HttpError as e:
        print(f"YouTube API error: {e}")
        return []
    except Exception as e:
        print(f"Error fetching YouTube trends: {e}")
        return []
