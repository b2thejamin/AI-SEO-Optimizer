"""
OpenAI GPT Service
Generates SEO-optimized content using OpenAI's GPT API.
"""

from openai import OpenAI
import json


def generate_seo_content(
    video_title: str,
    transcript: str,
    trending_keywords: list,
    api_key: str
) -> dict:
    """
    Generate SEO content using OpenAI GPT API.
    
    Args:
        video_title: Original video title
        transcript: Video transcript (if available)
        trending_keywords: List of trending keywords
        api_key: OpenAI API key
    
    Returns:
        Dictionary containing:
        - titles: List of 5 optimized video titles
        - description: SEO-rich video description
        - keywords: List of 10-20 keywords
        - hashtags: List of hashtags
    """
    try:
        client = OpenAI(api_key=api_key)
        
        # Prepare the prompt
        keywords_text = ", ".join(trending_keywords[:15])
        transcript_snippet = transcript[:500] if transcript else "No transcript provided."
        
        prompt = f"""You are an expert YouTube SEO specialist. Based on the following information, generate SEO-optimized content:

Original Video Title: {video_title}
Transcript Snippet: {transcript_snippet}
Trending Keywords: {keywords_text}

Please generate:
1. Five (5) optimized video titles that are catchy, SEO-friendly, and incorporate trending keywords
2. One SEO-rich video description (150-200 words) that naturally incorporates keywords and provides value
3. 15-20 relevant keywords/tags for the video
4. 10-15 relevant hashtags (with # symbol)

Format your response as JSON with the following structure:
{{
    "titles": ["title1", "title2", "title3", "title4", "title5"],
    "description": "full description here",
    "keywords": ["keyword1", "keyword2", ...],
    "hashtags": ["#hashtag1", "#hashtag2", ...]
}}"""

        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional YouTube SEO specialist who provides responses in JSON format."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        
        # Parse the response
        content = response.choices[0].message.content
        
        # Try to extract JSON from the response
        try:
            # Remove markdown code blocks if present
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()
            
            seo_content = json.loads(content)
        except json.JSONDecodeError:
            # If JSON parsing fails, create a structured response
            seo_content = {
                "titles": [
                    f"{video_title} - Ultimate Guide",
                    f"How to Master {video_title}",
                    f"{video_title}: Complete Tutorial",
                    f"Best {video_title} Tips & Tricks",
                    f"{video_title} - Everything You Need to Know"
                ],
                "description": f"Discover everything about {video_title}. {' '.join(trending_keywords[:5])}. Watch this comprehensive guide to learn more!",
                "keywords": trending_keywords[:20],
                "hashtags": [f"#{kw.replace(' ', '')}" for kw in trending_keywords[:15]]
            }
        
        # Ensure all required fields are present
        if "titles" not in seo_content:
            seo_content["titles"] = [video_title]
        if "description" not in seo_content:
            seo_content["description"] = f"Learn about {video_title}"
        if "keywords" not in seo_content:
            seo_content["keywords"] = trending_keywords[:20]
        if "hashtags" not in seo_content:
            seo_content["hashtags"] = [f"#{kw.replace(' ', '')}" for kw in trending_keywords[:15]]
        
        return seo_content
    
    except Exception as e:
        print(f"Error generating SEO content: {e}")
        # Return fallback content
        return {
            "titles": [
                f"{video_title} - Complete Guide",
                f"Master {video_title} Today",
                f"{video_title}: Step by Step",
                f"Ultimate {video_title} Tutorial",
                f"Everything About {video_title}"
            ],
            "description": f"Comprehensive guide about {video_title}. Learn everything you need to know in this detailed tutorial.",
            "keywords": trending_keywords[:20] if trending_keywords else [video_title],
            "hashtags": [f"#{kw.replace(' ', '')}" for kw in (trending_keywords[:15] if trending_keywords else [video_title])]
        }
