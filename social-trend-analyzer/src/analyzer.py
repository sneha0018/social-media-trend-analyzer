# analyzer.py

import re
from collections import defaultdict, Counter

class TrendAnalyzer:
    def __init__(self):
        self.word_freq = defaultdict(int)
        self.hashtag_freq = defaultdict(int)
    
    def process_message(self, message):
        # Lowercase for word counting
        message_lower = message.lower()
        
        # Extract hashtags with #
        hashtags = re.findall(r'#\w+', message)
        for tag in hashtags:
            self.hashtag_freq[tag] += 1
        
        # Remove hashtags from words
        words_only = re.sub(r'#\w+', '', message_lower)
        words = re.findall(r'\b\w+\b', words_only)
        for word in words:
            self.word_freq[word] += 1
    
    def get_top_words(self, n=5):
        return Counter(self.word_freq).most_common(n)
    
    def get_top_hashtags(self, n=5):
        return Counter(self.hashtag_freq).most_common(n)
    
    def get_prefix_suggestions(self, prefix, n=5):
        prefix_lower = prefix.lower()
        matching_words = {word: freq for word, freq in self.word_freq.items() if word.startswith(prefix_lower)}
        return Counter(matching_words).most_common(n)
