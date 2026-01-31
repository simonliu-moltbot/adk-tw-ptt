import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Optional
import re

# Base URL for PTT
PTT_BASE_URL = "https://www.ptt.cc"

# Session with Over18 cookie
session = requests.Session()
session.cookies.set("over18", "1", domain="ptt.cc")

def _get_soup(url: str) -> Optional[BeautifulSoup]:
    try:
        response = session.get(url, timeout=10)
        if response.status_code == 200:
            return BeautifulSoup(response.text, "html.parser")
        return None
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def list_hot_boards() -> List[Dict[str, str]]:
    """
    Lists the current popular boards on PTT.
    Returns: A list of dicts with 'name', 'nuser' (popularity), and 'class'.
    """
    url = f"{PTT_BASE_URL}/bbs/hotboards.html"
    soup = _get_soup(url)
    if not soup:
        return []

    boards = []
    for div in soup.find_all("div", class_="b-ent"):
        name_div = div.find("div", class_="board-name")
        nuser_div = div.find("div", class_="board-nuser")
        class_div = div.find("div", class_="board-class")
        title_div = div.find("div", class_="board-title")
        
        if name_div and nuser_div:
            boards.append({
                "name": name_div.text.strip(),
                "users": nuser_div.text.strip(),
                "category": class_div.text.strip() if class_div else "",
                "title": title_div.text.strip() if title_div else ""
            })
    return boards[:15]  # Return top 15

def get_board_articles(board: str, limit: int = 10) -> List[Dict[str, str]]:
    """
    Gets the latest articles from a specific board.
    Args:
        board: Board name (e.g., 'Gossiping', 'Stock').
        limit: Number of articles to return.
    """
    url = f"{PTT_BASE_URL}/bbs/{board}/index.html"
    soup = _get_soup(url)
    if not soup:
        return [{"error": f"Could not access board {board}"}]

    articles = []
    # PTT shows latest at bottom, so we might need to parse multiple pages or reverse.
    # The index page has the latest.
    
    # Check for 'r-ent' divs
    rent_divs = soup.find_all("div", class_="r-ent")
    
    # We want the newest (at the bottom), so reverse list
    for div in reversed(rent_divs):
        if len(articles) >= limit:
            break
            
        title_div = div.find("div", class_="title")
        meta_div = div.find("div", class_="meta")
        
        if title_div and title_div.a:
            link = title_div.a["href"]
            title = title_div.a.text.strip()
            
            # Skip deleted posts
            if "(本文已被刪除)" in title:
                continue
                
            author = meta_div.find("div", class_="author").text.strip() if meta_div else "unknown"
            date = meta_div.find("div", class_="date").text.strip() if meta_div else ""
            nrec = div.find("div", class_="nrec").text.strip() if div.find("div", class_="nrec") else "0"
            
            articles.append({
                "title": title,
                "author": author,
                "date": date,
                "push_count": nrec,
                "url": f"{PTT_BASE_URL}{link}",
                "board": board
            })
            
    return articles

def get_article_content(url: str) -> Dict[str, str]:
    """
    Fetches the content of a specific PTT article.
    Args:
        url: Full URL of the article (or relative path).
    """
    if not url.startswith("http"):
        url = f"{PTT_BASE_URL}{url}"
        
    soup = _get_soup(url)
    if not soup:
        return {"error": "Failed to load article"}
        
    main_content = soup.find("div", id="main-content")
    if not main_content:
        return {"error": "Content not found"}
        
    # Extract meta lines (Author, Title, Time)
    meta_lines = main_content.find_all("div", class_="article-metaline")
    meta_info = {}
    for line in meta_lines:
        tag = line.find("span", class_="article-meta-tag")
        val = line.find("span", class_="article-meta-value")
        if tag and val:
            meta_info[tag.text.strip()] = val.text.strip()
            
    # Remove meta lines and pushes from content text to get body
    for tag in main_content.find_all(["div", "span"], class_=["article-metaline", "article-metaline-right", "push"]):
        tag.extract()
        
    body_text = main_content.text.strip()
    # Truncate if too long for context
    if len(body_text) > 3000:
        body_text = body_text[:3000] + "...(truncated)"
        
    return {
        "title": meta_info.get("標題", "No Title"),
        "author": meta_info.get("作者", "Unknown"),
        "time": meta_info.get("時間", ""),
        "content": body_text
    }

def search_board(board: str, keyword: str) -> List[Dict[str, str]]:
    """
    Searches for a keyword in a specific board.
    """
    # PTT search: /bbs/<board>/search?q=<keyword>
    url = f"{PTT_BASE_URL}/bbs/{board}/search?q={keyword}"
    soup = _get_soup(url)
    if not soup:
        return []
        
    articles = []
    rent_divs = soup.find_all("div", class_="r-ent")
    
    for div in reversed(rent_divs): # Newest first
        if len(articles) >= 5:
            break
        title_div = div.find("div", class_="title")
        if title_div and title_div.a:
            articles.append({
                "title": title_div.a.text.strip(),
                "url": f"{PTT_BASE_URL}{title_div.a['href']}"
            })
            
    return articles
