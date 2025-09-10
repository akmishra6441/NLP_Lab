import nltk
from nltk.stem import WordNetLemmatizer

def lemmatize_words(words_list):
    lemmatizer = WordNetLemmatizer()
    lemmatized_forms = []

    print("--- Applying Lemmatization Rules ---")
    for word in words_list:
        lemma_n = lemmatizer.lemmatize(word, pos='n') 
        lemma_v = lemmatizer.lemmatize(word, pos='v')

        print(f"Original word: '{word}'")
        print(f"  - Lemma (as noun): '{lemma_n}'")
        print(f"  - Lemma (as verb): '{lemma_v}'")
        
        lemmatized_forms.append(lemma_v)
            
    return lemmatized_forms

if __name__ == "__main__":
    try:
        nltk.data.find('corpora/wordnet.zip')
    except nltk.downloader.DownloadError:
        print("Downloading 'wordnet' corpus...")
        nltk.download('wordnet')
    words_to_lemmatize = ["running", "cats", "flies", "geese", "jumped"]
    
    final_lemmas = lemmatize_words(words_to_lemmatize)
    print("\n--- Final Lemmatized Forms ---")
    print(final_lemmas)