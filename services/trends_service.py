"""
Google Trends Service
Fetches trending keywords using pytrends.
"""

from pytrends.request import TrendReq
import time


def fetch_google_trends(query: str, num_keywords: int = 10) -> list:
    """
    Fetch trending keywords from Google Trends.
    
    Args:
        query: Search query
        num_keywords: Number of keywords to fetch
    
    Returns:
        List of trending keywords
    """
    try:
        # Initialize pytrends
        pytrends = TrendReq(hl='en-US', tz=360)
        
        # Get related queries
        pytrends.build_payload([query], cat=0, timeframe='today 3-m', geo='', gprop='youtube')
        
        # Get related queries
        related_queries = pytrends.related_queries()
        
        keywords = set()
        
        # Extract keywords from related queries
        if query in related_queries:
            # Top queries
            if 'top' in related_queries[query] and related_queries[query]['top'] is not None:
                top_queries = related_queries[query]['top']['query'].tolist()
                keywords.update(top_queries[:num_keywords])
            
            # Rising queries
            if 'rising' in related_queries[query] and related_queries[query]['rising'] is not None:
                rising_queries = related_queries[query]['rising']['query'].tolist()
                keywords.update(rising_queries[:num_keywords])
        
        # Add a small delay to avoid rate limiting
        time.sleep(1)
        
        return list(keywords)[:num_keywords]
    
    except Exception as e:
        print(f"Error fetching Google Trends: {e}")
        # Return some basic keywords extracted from the query
        return query.split()[:5]
