import Stemmer # Porters algorithm. This is what is used in the C++ indexer
import re

class TextProcessor:
    def __init__(self):
        self.stemmer = Stemmer.Stemmer('porter')
        # List matches C++ list. If updated, ensure both lists are updated
        self.stop_words = set(["i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", "yourself", "yourselves", "he", "him", "his", "himself", "she", "her", "hers", "herself", "it", "its", "itself", "they", "them", "their", "theirs", "themselves", "what", "which", "who", "whom", "this", "that", "these", "those", "am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "having", "do", "does", "did", "doing", "a", "an", "the", "and", "but", "if", "or", "because", "as", "until", "while", "of", "at", "by", "for", "with", "about", "against", "between", "into", "through", "during", "before", "after", "above", "below", "to", "from", "up", "down", "in", "out", "on", "off", "over", "under", "again", "further", "then", "once", "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same", "so", "than", "too", "very", "s", "t", "can", "will", "just", "don", "should", "now"])

    def tokenize(self, text: str):
        tokens = []
        token = []

        text = text.lower()
        n = len(text)

        i = 0
        while i < n:
            c = text[i]

            # Alphanumeric → always allowed
            if c.isalnum():
                token.append(c)

            # Numeric punctuation: . or , followed by digit
            elif token and c in {'.', ','} and i + 1 < n and text[i + 1].isdigit():
                token.append(c)

            # Token boundary
            elif token:
                word = ''.join(token)
                if word not in self.stop_words:
                    stemmed = self.stemmer.stemWord(word)
                    if stemmed:
                        tokens.append(stemmed)
                token.clear()

            i += 1

        # Flush last token
        if token:
            word = ''.join(token)
            if word not in self.stop_words:
                stemmed = self.stemmer.stemWord(word)
                if stemmed:
                    tokens.append(stemmed)

        return tokens
