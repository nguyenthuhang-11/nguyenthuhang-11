import nltk
import re
import string  
# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
#Input text
text = """Good morning everyone, my name is Thu Hang, I'm 20 years old. Hear is my contact: 0869180337. I'm currently a student at HUFLIT, my major is Falcuty of English, specializing in English Language Teaching. 
I have a very close friend named Hieu Thao, she had a crush on student A. I have to admit that they are a really cute couple. If I had a chance, I'd love to attend in their wedding."""
print("Orginal Text:\n",text)
print("-" * 50)
#tokenization
tokens = word_tokenize(text)
print("Tokens:\n",tokens)
print("-" * 50)
#Lowercasing
lower_tokens = [token.lower() for token in tokens]
print("Lowercase Tokens:\n",lower_tokens)
print("-" * 50)
#Stopword Removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [token for token in lower_tokens if token not in stop_words]
print("Filtered Tokens (Stopwords Removed):\n",filtered_tokens)
print("-" * 50)
#Punctuation Removal
punctuations = string.punctuation
no_punct_tokens = [token for token in filtered_tokens if token not in punctuations]
print("Tokens without Punctuation:\n",no_punct_tokens)
print("-" * 50)
#Stemming
stemmer = PorterStemmer()
stemmed_tokens = [stemmer.stem(token) for token in no_punct_tokens]
print("Stemmed Tokens:\n",stemmed_tokens)
print("-" * 50)