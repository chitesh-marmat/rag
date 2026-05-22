"""
scraper.py — Run this once to build corpus.py from Wikipedia.
Usage: python scraper.py
"""

import os
import re
from urllib.parse import unquote
import requests
from bs4 import BeautifulSoup

# always write corpus.py next to this file, regardless of where the user runs from
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Wikipedia article titles grouped by domain
TOPICS = {
    "cs": [
        "Machine learning", "Neural network", "Deep learning", "Transformer (machine learning model)",
        "Convolutional neural network", "Recurrent neural network", "Gradient descent",
        "Backpropagation", "Sorting algorithm", "Binary search algorithm", "Hash table",
        "AVL tree", "Dijkstra%27s algorithm", "Dynamic programming", "Greedy algorithm",
        "Operating system", "Computer network", "Transmission Control Protocol",
        "Relational database", "NoSQL", "Natural language processing", "Tokenization (lexical analysis)",
        "Word embedding", "Cloud computing", "Docker (software)"
    ],
    "history": [
        "World War I", "World War II", "Cold War", "Roman Empire", "Ancient Greece",
        "Industrial Revolution", "French Revolution", "British Empire", "American Civil War",
        "Renaissance", "Mongol Empire", "Ancient Egypt", "Ottoman Empire", "Abolitionism",
        "Space Race", "Fall of the Berlin Wall", "Vietnam War", "Silk Road",
        "Byzantine Empire", "Age of Discovery", "Meiji Restoration", "Mughal Empire",
        "Russian Revolution", "Crusades", "Apartheid"
    ],
    "philosophy": [
        "Plato", "Aristotle", "Stoicism", "Ren%C3%A9 Descartes", "Immanuel Kant",
        "Utilitarianism", "Friedrich Nietzsche", "Existentialism", "Epistemology",
        "Philosophy of mind", "Free will", "Social contract", "Postmodernism",
        "Marxist philosophy", "Ethics of artificial intelligence", "Buddhist philosophy",
        "Confucianism", "Phenomenology (philosophy)", "Logic", "Virtue ethics"
    ],
    "finance": [
        "Stock market", "Bond (finance)", "Inflation", "Central bank", "Venture capital",
        "Private equity", "Cryptocurrency", "Modern portfolio theory", "Hedge fund",
        "Derivative (finance)", "Behavioral economics", "Microeconomics", "Macroeconomics",
        "Gross domestic product", "Government debt", "Initial public offering",
        "Financial crisis of 2007%E2%80%932008", "Compound interest", "Foreign exchange market",
        "Environmental, social, and governance"
    ],
    "geopolitics": [
        "NATO", "China%E2%80%93United States relations", "Russo-Ukrainian War",
        "Middle East", "United Nations Security Council", "BRICS", "Global supply chain",
        "Paris Agreement", "Belt and Road Initiative", "Nuclear Non-Proliferation Treaty",
        "Israeli%E2%80%93Palestinian conflict", "India%E2%80%93Pakistan relations",
        "Association of Southeast Asian Nations", "African Union", "Cyberwarfare",
        "Soft power", "Refugee crisis", "Energy security", "Taiwan Strait", "Sanctions (law)"
    ],
    "sports": [
        "FIFA World Cup", "National Basketball Association", "Cricket",
        "Olympic Games", "Tour de France", "Tennis", "Sports psychology",
        "Doping in sport", "Athlete", "National Football League",
        "Formula One", "Boxing", "Athletics (sport)", "Esports",
        "Women in sport", "Sports injury", "Association football tactics",
        "Basketball", "Swimming (sport)", "Winter Olympic Games"
    ],
    "fashion": [
        "Haute couture", "Paris Fashion Week", "Fast fashion", "Sustainable fashion",
        "Jeans", "Streetwear", "Chanel", "Fashion photography",
        "Cultural appropriation in fashion", "Fashion forecasting",
        "Vintage clothing", "Social media and fashion", "Fashion law",
        "Textile", "Gender-neutral clothing", "Athleisure",
        "Milan Fashion Week", "New York Fashion Week", "Luxury goods", "Fashion design"
    ],
    "lifestyle": [
        "Sleep", "Mindfulness", "Nutrition", "Intermittent fasting",
        "Getting Things Done", "Work%E2%80%93life balance", "Minimalism",
        "Urbanization", "Digital detox", "Habit", "Journaling",
        "Travel", "Social media and mental health", "Feng shui",
        "Parenting styles", "Pet", "Hobby", "Community",
        "Ageing", "Morning routine"
    ],
    "consulting": [
        "Management consulting", "McKinsey %26 Company", "MECE principle",
        "Issue tree", "Case interview", "Boston Consulting Group",
        "Big Four accounting organizations", "Porter%27s five forces analysis",
        "Value chain", "Change management", "Organizational design",
        "Digital transformation", "Due diligence", "Go-to-market strategy",
        "Project management", "Agile software development", "Waterfall model",
        "Pyramid principle", "Pricing strategies", "Post-merger integration"
    ]
}

DEMO_QUERIES = [
    "How does machine learning use gradient descent to optimize neural networks?",
    "What caused the fall of the Roman Empire and how did it shape medieval Europe?",
    "How does inflation affect central bank monetary policy and interest rates?",
    "What is the role of NATO in geopolitics and collective defense?",
    "How has fast fashion affected the environment and sustainable clothing trends?"
]


def fetch_wikipedia_paragraphs(article_title, max_paragraphs=3):
    """Fetch clean paragraphs from a Wikipedia article."""
    url = f"https://en.wikipedia.org/wiki/{article_title}"
    try:
        resp = requests.get(url, timeout=10, headers={"User-Agent": "RAG-CourseProject/1.0"})
        if resp.status_code != 200:
            print(f"  [!] Could not fetch: {article_title} (status {resp.status_code})")
            return []

        soup = BeautifulSoup(resp.text, "html.parser")
        content_div = soup.find("div", {"id": "mw-content-text"})
        if not content_div:
            return []

        paragraphs = []
        for p_tag in content_div.find_all("p"):
            text = p_tag.get_text()
            # remove all bracket-style markers: [1], [42], [a], [AB], [note 1], [citation needed]
            text = re.sub(r"\[[^\]]{1,30}\]", "", text)
            text = text.strip()
            # skip very short paragraphs (likely just a sentence fragment)
            if len(text) > 100:
                paragraphs.append(text)
            if len(paragraphs) >= max_paragraphs:
                break

        return paragraphs

    except Exception as e:
        print(f"  [!] Error fetching {article_title}: {e}")
        return []


def scrape_all(topics, max_per_article=3):
    """Scrape all articles and return a flat list of paragraphs."""
    all_paragraphs = []

    for domain, articles in topics.items():
        print(f"\n[{domain.upper()}]")
        for title in articles:
            display = unquote(title)  # decode all %xx sequences for readable display
            print(f"  Scraping: {display} ...", end=" ", flush=True)
            paras = fetch_wikipedia_paragraphs(title, max_paragraphs=max_per_article)
            all_paragraphs.extend(paras)
            print(f"got {len(paras)} paragraphs")

    return all_paragraphs


def save_corpus(paragraphs):
    """Write corpus.py with the scraped paragraphs and demo queries."""
    lines = []
    lines.append("# Auto-generated by scraper.py — do not edit manually")
    lines.append("# Re-run: python scraper.py")
    lines.append("")
    lines.append("CORPUS = [")
    for para in paragraphs:
        # repr() handles all escaping (quotes, newlines, backslashes) safely
        lines.append(f"    {repr(para)},")

    lines.append("]")
    lines.append("")
    lines.append("DEMO_QUERIES = [")
    for q in DEMO_QUERIES:
        lines.append(f'    "{q}",')
    lines.append("]")
    lines.append("")

    output_path = os.path.join(SCRIPT_DIR, "corpus.py")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"\ncorpus.py written with {len(paragraphs)} paragraphs.")


def main():
    print("=" * 50)
    print("Wikipedia Scraper — building corpus.py")
    print("=" * 50)

    paragraphs = scrape_all(TOPICS, max_per_article=3)

    print(f"\nTotal paragraphs collected: {len(paragraphs)}")
    save_corpus(paragraphs)
    print("Done! You can now run: python main.py")


if __name__ == "__main__":
    main()
