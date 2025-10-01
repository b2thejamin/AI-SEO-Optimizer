"""
File Service
Handles creation of downloadable SEO packages.
"""

from datetime import datetime
from pathlib import Path


def create_seo_package(
    video_title: str,
    seo_content: dict,
    keywords: list,
    output_dir: Path
) -> str:
    """
    Create a downloadable SEO package as a text file.
    
    Args:
        video_title: Original video title
        seo_content: Generated SEO content
        keywords: List of trending keywords
        output_dir: Directory to save the file
    
    Returns:
        Filename of the created package
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"seo_package_{timestamp}.txt"
    filepath = output_dir / filename
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write("=" * 80 + "\n")
        f.write("AI SEO OPTIMIZER - SEO PACKAGE\n")
        f.write("=" * 80 + "\n\n")
        
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Original Title: {video_title}\n\n")
        
        f.write("-" * 80 + "\n")
        f.write("OPTIMIZED VIDEO TITLES\n")
        f.write("-" * 80 + "\n\n")
        
        for i, title in enumerate(seo_content.get("titles", []), 1):
            f.write(f"{i}. {title}\n")
        
        f.write("\n" + "-" * 80 + "\n")
        f.write("SEO-RICH DESCRIPTION\n")
        f.write("-" * 80 + "\n\n")
        
        f.write(seo_content.get("description", "") + "\n\n")
        
        f.write("-" * 80 + "\n")
        f.write("KEYWORDS/TAGS\n")
        f.write("-" * 80 + "\n\n")
        
        keywords_list = seo_content.get("keywords", [])
        for i, keyword in enumerate(keywords_list, 1):
            f.write(f"{i}. {keyword}\n")
        
        f.write("\n" + "-" * 80 + "\n")
        f.write("HASHTAGS\n")
        f.write("-" * 80 + "\n\n")
        
        hashtags = seo_content.get("hashtags", [])
        f.write(" ".join(hashtags) + "\n\n")
        
        if keywords:
            f.write("-" * 80 + "\n")
            f.write("TRENDING KEYWORDS (from APIs)\n")
            f.write("-" * 80 + "\n\n")
            
            for i, keyword in enumerate(keywords[:20], 1):
                f.write(f"{i}. {keyword}\n")
        
        f.write("\n" + "=" * 80 + "\n")
        f.write("End of SEO Package\n")
        f.write("=" * 80 + "\n")
    
    return filename
