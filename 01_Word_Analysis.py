import nltk
from nltk.tokenize import word_tokenize
from nltk import pos_tag
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
import warnings
warnings.filterwarnings('ignore')


import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import string

import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import string

nltk.download('stopwords')

stop_words = stopwords.words("english")
ps = PorterStemmer()

import nltk
from nltk.tokenize import word_tokenize
from nltk import pos_tag


nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')

text = "I'm Abhishekh Mishra. I study in Babu Banarasi Das University in School oF Engineering"

words = word_tokenize(text)

pos_tags = pos_tag(words)

print("Original Text:")
print(text)

print("\nPoS Tagging Result:")
for word, pos_tag in pos_tags:
    print(f"{word}: {pos_tag}")



from nltk.chunk.regexp import tag_pattern2re_pattern

print("Chunk Pattern : ", tag_pattern2re_pattern('<DT>?<NN.*>+'))





import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer

text = "I'm Abhishekh  Mishra studying in Babu Banarasi Das University. I'm Currently pursuing Btech"


words = word_tokenize(text)
sentences = sent_tokenize(text)
print(words)
print(sentences)



from nltk.stem import WordNetLemmatizer
import nltk
nltk.download('wordnet')



wl = WordNetLemmatizer()
words = ["flyed","history","killing","killed","jumping","jumped","study","studying"]
for i in words:
  print(i,"-->",wl.lemmatize(i, pos = "v"))




from nltk.stem import PorterStemmer
ps = PorterStemmer()

for i in words:
  print(i,"-->",ps.stem(i))