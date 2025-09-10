from collections import defaultdict

def apply_add_delete_rules(word, add_delete_table):
    normalized_word = word.lower()
    
    for delete_suffix, add_suffix in add_delete_table.items():
        if normalized_word.endswith(delete_suffix):
            stem = normalized_word[:-len(delete_suffix)] + add_suffix
            print(f"Applying rule: Delete '{delete_suffix}', Add '{add_suffix}' -> '{stem}'")
            return stem
            
    return normalized_word

if __name__ == "__main__":
    add_delete_table = {
        "ing": "",    # running -> run
        "es": "",     # taxes -> tax
        "s": "",      # cats -> cat
        "ed": "",     # jumped -> jump
        "ies": "y",   # flies -> fly
        "ly": "",     # happily -> happy
    }
    
    words_to_stem = ["running", "cats", "flies", "happily", "jumping"]
    
    print("--- Applying Morphological Rules ---")
    for word in words_to_stem:
        stemmed_word = apply_add_delete_rules(word, add_delete_table)
        print(f"Original word: '{word}' | Stemmed word: '{stemmed_word}'\n")

    unmatched_word = "beautiful"
    print("--- Testing a word with no matching rule ---")
    stemmed_unmatched = apply_add_delete_rules(unmatched_word, add_delete_table)
    print(f"Original word: '{unmatched_word}' | Stemmed word: '{stemmed_unmatched}'")
    print("\n" + "="*30 + "\n")