# topics.py — Edit this to control which Wikipedia articles get scraped.
# Add your own domains and article titles here, then re-run: python scraper.py

WIKIPEDIA_TOPICS = {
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
        "Fashion forecasting", "Vintage clothing", "Fashion law",
        "Textile", "Athleisure", "Milan Fashion Week", "New York Fashion Week",
        "Luxury goods", "Fashion design"
    ],
    "lifestyle": [
        "Sleep", "Mindfulness", "Nutrition", "Intermittent fasting",
        "Getting Things Done", "Work%E2%80%93life balance", "Minimalism",
        "Urbanization", "Digital detox", "Habit", "Travel",
        "Social media and mental health", "Feng shui", "Parenting styles",
        "Pet", "Hobby", "Community", "Ageing"
    ],
    "consulting": [
        "Management consulting", "McKinsey %26 Company", "MECE principle",
        "Issue tree", "Case interview", "Boston Consulting Group",
        "Porter%27s five forces analysis", "Value chain", "Change management",
        "Organizational design", "Digital transformation", "Due diligence",
        "Go-to-market strategy", "Project management", "Agile software development",
        "Waterfall model", "Pricing strategies", "Post-merger integration"
    ]
}

DEMO_QUERIES = [
    "How does machine learning use gradient descent to optimize neural networks?",
    "What caused the fall of the Roman Empire and how did it shape medieval Europe?",
    "How does inflation affect central bank monetary policy and interest rates?",
    "What is the role of NATO in geopolitics and collective defense?",
    "How has fast fashion affected the environment and sustainable clothing trends?"
]
