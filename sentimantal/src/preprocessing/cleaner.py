import re
import emoji
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download necessary NLTK data
def setup_nltk():
    resources = [
        ('corpora/stopwords', 'stopwords'),
        ('corpora/wordnet', 'wordnet'),
        ('corpora/omw-1.4', 'omw-1.4'),
        ('tokenizers/punkt', 'punkt'),
        ('tokenizers/punkt_tab', 'punkt_tab')
    ]
    for path, name in resources:
        try:
            nltk.data.find(path)
        except LookupError:
            print(f"Downloading NLTK resource: {name}...")
            nltk.download(name)

setup_nltk()

class TextCleaner:
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
        
        # Common social media slang dictionary
        self.slang_dict = {
            "gr8": "great",
            "brb": "be right back",
            "btw": "by the way",
            "omg": "oh my god",
            "u": "you",
            "r": "are",
            "idk": "i don't know",
            "lol": "laughing out loud",
            "asap": "as soon as possible",
            "tbt": "throwback thursday",
            "tbh": "to be honest",
            "imho": "in my humble opinion",
            "dm": "direct message",
            "rt": "retweet"
        }

    def convert_emojis(self, text):
        """Converts emojis into descriptive text."""
        return emoji.demojize(text, delimiters=(" ", " "))

    def expand_slang(self, text):
        """Replaces common social media slang with expanded forms."""
        words = text.split()
        expanded_words = [self.slang_dict.get(word.lower(), word) for word in words]
        return " ".join(expanded_words)

    def remove_boilerplate(self, text):
        """Removes common YouTube description boilerplate."""
        patterns = [
            r'copyright disclaimer under section \d+',
            r'fair use is a use permitted by copyright statutes',
            r'allowance is made for "fair use"',
            r'video credit :-.*',
            r'subscribe to.*',
            r'email -.*',
            r'regards,.*',
            r'#\S+', # remove hashtags
            r'-{3,}' # remove separator lines
        ]
        curr_text = text.lower()
        for pattern in patterns:
            curr_text = re.sub(pattern, '', curr_text)
        return curr_text

    def clean(self, text):
        """Full cleaning pipeline."""
        if not text:
            return ""

        # 1. Convert emojis
        text = self.convert_emojis(text)

        # 2. Lowercase
        text = text.lower()

        # 3. Remove Boilerplate (Legal text, links, etc)
        text = self.remove_boilerplate(text)

        # 4. Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)

        # 5. Expand Slang
        text = self.expand_slang(text)

        # 6. Remove special characters and numbers (optional, keeping some for context)
        text = re.sub(r'[^a-zA-Z\s]', '', text)

        # 6. Tokenize and remove stopwords/lemmatize
        tokens = nltk.word_tokenize(text)
        cleaned_tokens = [
            self.lemmatizer.lemmatize(word) 
            for word in tokens 
            if word not in self.stop_words
        ]

        return " ".join(cleaned_tokens)

if __name__ == "__main__":
    # Test
    cleaner = TextCleaner()
    test_text = "This movie is gr8! 😊 I love it so much #amazing https://test.com"
    print(f"Original: {test_text}")
    print(f"Cleaned: {cleaner.clean(test_text)}")
