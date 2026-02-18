import random

# 1. The "Training Data"
# Real LLMs use the internet. We will use a small repeated text to teach patterns.
text_corpus = """
The code is fast. The code is clean. 
The code is buggy. The developer is tired. 
The developer is happy. The cat is hungry.
"""

def train_markov_chain(text):
    """
    Builds a dictionary where:
    Key = Current Word
    Value = List of possible Next Words
    """
    words = text.split()
    chain = {}
    
    # Look at every word and record what comes next
    for i in range(len(words) - 1):
        current_word = words[i]
        next_word = words[i + 1]
        
        if current_word not in chain:
            chain[current_word] = []
        
        chain[current_word].append(next_word)
        
    return chain

def generate_sentence(chain, start_word, length=10):
    """
    Predicts the next word based on the current word's probability.
    """
    current_word = start_word
    sentence = [current_word]
    
    for _ in range(length):
        if current_word in chain:
            # This is the "Probability Distribution" part
            # Randomly choose the next word from the list of observed followers
            next_word = random.choice(chain[current_word])
            sentence.append(next_word)
            current_word = next_word
        else:
            break
            
    return " ".join(sentence)

if __name__ == "__main__":
    # Train the model
    model = train_markov_chain(text_corpus)
    
    # View the "Brain" (The Probabilities)
    print("\n--- Model Probabilities ---")
    print(f"If word is 'The', next can be: {model.get('The')}")
    print(f"If word is 'is', next can be: {model.get('is')}")
    print("-" * 30)

    # Generate new text
    print("\n--- AI Generation ---")
    print(generate_sentence(model, start_word="The", length=7))
