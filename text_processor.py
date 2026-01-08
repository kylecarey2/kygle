import Stemmer # Porters algorithm. This is what is used in the C++ indexer
import re

class TextProcessor:
    def __init__(self):
        self.stemmer = Stemmer.Stemmer("english")
        # List matches C++ list. If updated, ensure both lists are updated
        self.stop_words = set(["i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", "yourself", "yourselves", "he", "him", "his", "himself", "she", "her", "hers", "herself", "it", "its", "itself", "they", "them", "their", "theirs", "themselves", "what", "which", "who", "whom", "this", "that", "these", "those", "am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "having", "do", "does", "did", "doing", "a", "an", "the", "and", "but", "if", "or", "because", "as", "until", "while", "of", "at", "by", "for", "with", "about", "against", "between", "into", "through", "during", "before", "after", "above", "below", "to", "from", "up", "down", "in", "out", "on", "off", "over", "under", "again", "further", "then", "once", "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same", "so", "than", "too", "very", "s", "t", "can", "will", "just", "don", "should", "now"])

    def tokenize(self, text: str):
        text = text.lower() # lowercase

        text = re.sub(r'[^a-z0-9\s]', '', text) # remove all non-(alphanumeric/spaces) characters 

        # Iterate over tokens, adding to processed_tokens if valid
        raw_tokens = text.split()
        processed_tokens = []

        for token in raw_tokens:
            if token in self.stop_words:
                continue

            stemmed_token = self.stemmer.stemWord(token)
            if stemmed_token:
                processed_tokens.append(stemmed_token)

        return processed_tokens
