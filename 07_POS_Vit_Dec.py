import re
from collections import defaultdict

def calculate_hmm_matrices(corpus):
    transition_counts = defaultdict(int)
    tag_counts = defaultdict(int)
    word_given_tag_counts = defaultdict(int)
    all_tags = set()
    
    for sentence in corpus:
        previous_tag = "<s>"
        tag_counts[previous_tag] += 1
        
        for word, tag in sentence:
            word = word.lower()
            all_tags.add(tag)
            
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
            
    return transition_matrix, emission_matrix, all_tags

def viterbi_decode(sentence, transition_probs, emission_probs, all_tags):
    normalized_sentence = [word.lower() for word in sentence]
    
    viterbi_table = defaultdict(lambda: defaultdict(float))
    backpointers = defaultdict(lambda: defaultdict(str))
    
    possible_tags = all_tags.union(["<s>"])

    first_word = normalized_sentence[0]
    for tag in possible_tags:
        if tag != "<s>": 
            viterbi_table[0][tag] = transition_probs[("<s>", tag)] * emission_probs[(first_word, tag)]
            backpointers[0][tag] = "<s>"

    for i in range(1, len(normalized_sentence)):
        current_word = normalized_sentence[i]
        
        for current_tag in all_tags:
            max_prob = 0.0
            best_prev_tag = ""
            
            for prev_tag in all_tags:
                prob = viterbi_table[i-1][prev_tag] * transition_probs[(prev_tag, current_tag)] * emission_probs[(current_word, current_tag)]
                
                if prob > max_prob:
                    max_prob = prob
                    best_prev_tag = prev_tag
            
            viterbi_table[i][current_tag] = max_prob
            backpointers[i][current_tag] = best_prev_tag

    max_prob = 0.0
    last_tag = ""
    last_word_index = len(normalized_sentence) - 1
    
    for tag in all_tags:
        if viterbi_table[last_word_index][tag] > max_prob:
            max_prob = viterbi_table[last_word_index][tag]
            last_tag = tag

    best_tag_sequence = [last_tag]
    for i in range(last_word_index, 0, -1):
        prev_tag = backpointers[i][best_tag_sequence[-1]]
        best_tag_sequence.append(prev_tag)

    return list(reversed(best_tag_sequence))


if __name__ == "__main__":
    sample_corpus = [
        [("I", "NNP"), ("am", "VBD"), ("a", "DT"), ("student", "NN")],
        [("He", "NNP"), ("is", "VBD"), ("a", "DT"), ("teacher", "NN")],
        [("She", "NNP"), ("went", "VBD"), ("to", "IN"), ("school", "NN")],
        [("The", "DT"), ("weather", "NN"), ("is", "VBD"), ("very", "RB"), ("nice", "JJ")]
    ]
    
    transition_probs, emission_probs, all_tags = calculate_hmm_matrices(sample_corpus)
    
    test_sentence = ["I", "am", "a", "teacher"]
    
    predicted_tags = viterbi_decode(test_sentence, transition_probs, emission_probs, all_tags)
    
    print("Test Sentence:", " ".join(test_sentence))
    print("Predicted Tags:", predicted_tags)
