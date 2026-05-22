"""
preprocess.py — Clean and tokenize text for the RAG pipeline.
"""

import string

# basic stopwords — common words that don't carry meaning for retrieval
STOPWORDS = {
    # articles, conjunctions, prepositions
    "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for",
    "of", "with", "by", "from", "up", "into", "through", "during", "about",
    "over", "under", "again", "further", "once", "between", "among", "after",
    "before", "against", "along", "around", "per",
    # be-verbs and auxiliaries
    "is", "are", "was", "were", "be", "been", "being", "have", "has", "had",
    "do", "does", "did", "will", "would", "could", "should", "may", "might",
    "shall", "can", "not", "need", "dare",
    # pronouns
    "it", "its", "this", "that", "these", "those", "i", "we", "you",
    "he", "she", "they", "my", "your", "his", "her", "our", "their",
    "them", "him", "us", "me", "itself", "themselves", "himself", "herself",
    # common verbs that carry no topic signal
    "use", "used", "using", "uses", "make", "made", "makes", "making",
    "get", "got", "gets", "getting", "give", "gave", "gives", "given",
    "take", "took", "takes", "taken", "come", "came", "comes", "coming",
    "go", "went", "goes", "going", "know", "knew", "known", "see", "seen",
    "say", "said", "says", "call", "called", "calls", "include", "included",
    "includes", "including", "refer", "referred", "refers", "based", "base",
    "become", "became", "becomes", "allow", "allows", "allowed", "provide",
    "provides", "provided", "consider", "considered", "relates", "related",
    # adverbs, conjunctions, determiners
    "as", "if", "then", "than", "so", "also", "just", "more", "most",
    "which", "who", "what", "when", "where", "how", "all", "any", "both",
    "each", "few", "other", "there", "here", "while", "such", "only",
    "very", "well", "however", "therefore", "thus", "often", "usually",
    "generally", "commonly", "typically", "now", "yet", "still", "even",
    "many", "much", "some", "same", "different", "new", "old", "first",
    "last", "one", "two", "three", "four", "five", "known", "whether"
}


def clean_text(text):
    """Lowercase and remove punctuation from text."""
    text = text.lower()
    # remove every punctuation character
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text


def tokenize(text):
    """Split cleaned text into individual word tokens."""
    return text.split()


def remove_stopwords(tokens):
    """Remove common stopwords that don't help with relevance scoring."""
    return [t for t in tokens if t not in STOPWORDS]


def preprocess(text):
    """Full pipeline: clean → tokenize → remove stopwords. Returns token list."""
    cleaned = clean_text(text)
    tokens = tokenize(cleaned)
    tokens = remove_stopwords(tokens)
    return tokens
