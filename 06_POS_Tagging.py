import re
from collections import defaultdict

def calculate_hmm_matrices(corpus):
    transition_counts = defaultdict(int)
    tag_counts = defaultdict(int)
    emission_counts = defaultdict(int)
    word_given_tag_counts = defaultdict(int)
    
    for sentence in corpus:
        previous_tag = "<s>"
        tag_counts[previous_tag] += 1
        
        for word, tag in sentence:
            word = word.lower()
            
            tag_counts[tag] += 1
            
            transition_counts[(previous_tag, tag)] += 1
            
            word_given_tag_counts[(word, tag)] += 1
            
            previous_tag = tag

    transition_matrix = defaultdict(float)
    emission_matrix = defaultdict(float)
    
    for (prev_tag, current_tag), count in transition_counts.items():
        if tag_counts[prev_tag] > 0:
            transition_matrix[(prev_tag, current_tag)] = count / tag_counts[prev_tag]
            
    for (word, tag), count in word_given_tag_counts.items():
        if tag_counts[tag] > 0:
            emission_matrix[(word, tag)] = count / tag_counts[tag]
            
    return transition_matrix, emission_matrix

if __name__ == "__main__":
    # Define a small, pre-tagged corpus for demonstration
    # Tags used:
    # NNP: Proper Noun
    # NN: Noun, singular or mass
    # VBD: Verb, past tense
    # DT: Determiner
    # IN: Preposition or subordinating conjunction
    # JJ: Adjective
    # RB: Adverb
    
    sample_corpus = [
        [("I", "NNP"), ("am", "VBD"), ("a", "DT"), ("student", "NN")],
        [("He", "NNP"), ("is", "VBD"), ("a", "DT"), ("teacher", "NN")],
        [("She", "NNP"), ("went", "VBD"), ("to", "IN"), ("school", "NN")],
        [("The", "DT"), ("weather", "NN"), ("is", "VBD"), ("very", "RB"), ("nice", "JJ")]
    ]
    
    transition_probs, emission_probs = calculate_hmm_matrices(sample_corpus)
    
    print("--- HMM Transition Matrix ---")
    for (prev_tag, current_tag), prob in transition_probs.items():
        print(f"P({current_tag} | {prev_tag}) = {prob:.4f}")
        
    print("\n" + "="*40 + "\n")
    
    print("--- HMM Emission Matrix ---")
    for (word, tag), prob in emission_probs.items():
        print(f"P({word} | {tag}) = {prob:.4f}")