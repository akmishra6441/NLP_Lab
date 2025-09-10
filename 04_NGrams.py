import re
from collections import defaultdict

def preprocess_corpus(corpus):
    processed_corpus = []
    for sentence in corpus:
        
        sentence = sentence.lower()
        
        sentence = re.sub(r'[^\w\s]', '', sentence)
        
        processed_sentence = f"<s> {sentence} </s>"
        processed_corpus.append(processed_sentence)
    return processed_corpus

def create_bigram_model(processed_corpus):
    bigram_counts = defaultdict(int)
    unigram_counts = defaultdict(int)
    
    for sentence in processed_corpus:
        tokens = sentence.split()
        
        
        for word in tokens:
            unigram_counts[word] += 1
        
        
        for i in range(len(tokens) - 1):
            bigram = (tokens[i], tokens[i+1])
            bigram_counts[bigram] += 1
            
    return bigram_counts, unigram_counts

def calculate_bigram_probability(bigram, bigram_counts, unigram_counts):
    preceding_word = bigram[0]
    if unigram_counts[preceding_word] == 0:
        return 0.0
    
    return bigram_counts[bigram] / unigram_counts[preceding_word]

def calculate_sentence_probability(sentence, bigram_counts, unigram_counts):
    
    sentence = f"<s> {sentence.lower()} </s>"
    tokens = sentence.split()
    
    sentence_probability = 1.0
    
    for i in range(len(tokens) - 1):
        current_bigram = (tokens[i], tokens[i+1])
        prob = calculate_bigram_probability(current_bigram, bigram_counts, unigram_counts)
        sentence_probability *= prob
        
    return sentence_probability

if __name__ == "__main__":
    my_corpus = [
        "I am a student.",
        "He is a teacher.",
        "The student is a boy.",
        "The teacher is a man."
    ]
    
    processed_corpus = preprocess_corpus(my_corpus)
    print("Processed Corpus:")
    for sent in processed_corpus:
        print(sent)
    print("\n" + "="*30 + "\n")
    
    bigram_counts, unigram_counts = create_bigram_model(processed_corpus)
    print("Unigram Counts:")
    print(unigram_counts)
    print("\nBigram Counts:")
    print(bigram_counts)
    print("\n" + "="*30 + "\n")
    
    print("Bigram Probabilities:")
    print(f"P('am' | 'i') = {calculate_bigram_probability(('i', 'am'), bigram_counts, unigram_counts):.4f}")
    print(f"P('student' | 'a') = {calculate_bigram_probability(('a', 'student'), bigram_counts, unigram_counts):.4f}")
    print(f"P('teacher' | 'a') = {calculate_bigram_probability(('a', 'teacher'), bigram_counts, unigram_counts):.4f}")
    print("\n" + "="*30 + "\n")
    
    new_sentence = "I am a boy."
    sentence_prob = calculate_sentence_probability(new_sentence, bigram_counts, unigram_counts)
    print(f"Probability of the sentence '{new_sentence}': {sentence_prob:.4f}")
    
    
    new_sentence_unseen = "I am a girl."
    unseen_prob = calculate_sentence_probability(new_sentence_unseen, bigram_counts, unigram_counts)
    print(f"Probability of the sentence '{new_sentence_unseen}': {unseen_prob:.4f}")
