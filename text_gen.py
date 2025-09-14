import random
import string
with open('shakespeare.txt', 'r') as file:
    text = file.read()

print("Original text:")
print(text[:100])  # Show first 100 characters
print("\n" + "="*50 + "\n")

# Step 2a: Convert to lowercase and split into words
words = text.lower().split()
print("Total words:", len(words))
print("First 10 words:", words[:10])
print("\n" + "="*50 + "\n")

# Step 2b: Remove punctuation from words

clean_words = []
for word in words:
    # Remove punctuation from each word
    cleaned = word.translate(str.maketrans('', '', string.punctuation))
    if cleaned:  # Only add if word isn't empty after cleaning
        clean_words.append(cleaned)

print("After removing punctuation:")
print("Total clean words:", len(clean_words))
print("First 10 clean words:", clean_words[:10])
print("\n" + "="*50 + "\n")

# Step 2c: Show some examples of the cleaning
print("Before and after punctuation removal:")
for i in range(5):
    print(
        f"'{words[i]}' -> '{clean_words[i] if i < len(clean_words) else 'removed'}'")
print("\n" + "="*50 + "\n")  # Step 2d: Final summary
print("Final summary:")

# Step 3: Creating Bigrams (pairs of consecutive words)

print("="*50)
print("STEP 3: Creating Bigrams")
print("="*50)

# Create bigrams from our clean words
bigrams = []
for i in range(len(clean_words) - 1):
    # Take current word and next word as a pair
    bigram = (clean_words[i], clean_words[i + 1])
    bigrams.append(bigram)

print(f"Total bigrams created: {len(bigrams)}")
print("\nFirst 10 bigrams:")
for i in range(10):
    print(f"{i+1}: {bigrams[i]}")

print("\nLast 5 bigrams:")
for i in range(-5, 0):
    print(f"{len(bigrams) + i + 1}: {bigrams[i]}")

# Show how bigrams work with a simple example
print("\n" + "="*30)
print("Example of how bigrams work:")
print("="*30)
example = ["hello", "world", "how", "are", "you"]
example_bigrams = []
for i in range(len(example) - 1):
    example_bigrams.append((example[i], example[i + 1]))

print(f"Words: {example}")
print(f"Bigrams: {example_bigrams}")

# Step 4: Count bigram occurrences and calculate probabilities

print("="*50)
print("STEP 4: Counting and Probabilities")
print("="*50)

# Count how many times each bigram appears
bigram_counts = {}
for bigram in bigrams:
    if bigram in bigram_counts:
        bigram_counts[bigram] += 1
    else:
        bigram_counts[bigram] = 1

print("Most common bigrams:")
# Sort by count and show top 10
sorted_bigrams = sorted(bigram_counts.items(),
                        key=lambda x: x[1], reverse=True)
for i in range(min(10, len(sorted_bigrams))):
    bigram, count = sorted_bigrams[i]
    print(f"'{bigram[0]}' -> '{bigram[1]}': {count} times")

# Count how many times each first word appears
first_word_counts = {}
for bigram in bigrams:
    first_word = bigram[0]
    if first_word in first_word_counts:
        first_word_counts[first_word] += 1
    else:
        first_word_counts[first_word] = 1

print(f"\nTotal unique first words: {len(first_word_counts)}")

# Calculate transition probabilities
print("\nTransition Probabilities:")
print("(showing probabilities for words that appear multiple times as first word)")

for first_word, total_count in first_word_counts.items():
    if total_count > 1:  # Only show if word appears multiple times
        print(f"\nAfter '{first_word}' (appears {total_count} times):")

        # Find all words that follow this first_word
        for bigram, count in bigram_counts.items():
            if bigram[0] == first_word:
                probability = count / total_count
                print(
                    f"  -> '{bigram[1]}': {count}/{total_count} = {probability:.2f} ({probability*100:.1f}%)")
                # Step 5: Text Generation using Markov Chain


print("="*50)
print("STEP 5: Generating New Text!")
print("="*50)

# Build a transition table for easier text generation
transition_table = {}
for bigram in bigrams:
    first_word, second_word = bigram
    if first_word not in transition_table:
        transition_table[first_word] = []
    transition_table[first_word].append(second_word)

print("Transition table built!")
print(f"Total words that can start sequences: {len(transition_table)}")

# Function to generate text


def generate_text(start_word, num_words):
    if start_word not in transition_table:
        return f"Sorry, '{start_word}' not found in training data."

    result = [start_word]
    current_word = start_word

    for _ in range(num_words - 1):
        if current_word in transition_table:
            # Pick a random next word from possible options
            next_words = transition_table[current_word]
            next_word = random.choice(next_words)
            result.append(next_word)
            current_word = next_word
        else:
            break  # No more words to follow

    return " ".join(result)


# Generate some text samples
print("\n" + "="*30)
print("Generated Text Samples:")
print("="*30)

# Try different starting words
start_words = ["it", "she", "her", "o", "that"]
for start_word in start_words:
    if start_word in transition_table:
        generated = generate_text(start_word, 10)
        print(f"\nStarting with '{start_word}':")
        print(generated)

# Generate longer samples
print("\n" + "="*30)
print("Longer Generated Samples:")
print("="*30)

for i in range(3):
    # Pick a random starting word
    start_word = random.choice(list(transition_table.keys()))
    generated = generate_text(start_word, 15)
    print(f"\nSample {i+1}:")
    print(generated)
# IMPROVED TEXT GENERATION

print("\n" + "="*50)
print("IMPROVED TEXT GENERATION")
print("="*50)

# Method 1: Use trigrams (3-word sequences) for more context


def create_trigrams(words):
    trigrams = []
    for i in range(len(words) - 2):
        trigram = (words[i], words[i + 1], words[i + 2])
        trigrams.append(trigram)
    return trigrams


# Create trigrams
trigrams = create_trigrams(clean_words)
print(f"Created {len(trigrams)} trigrams")

# Build trigram transition table
trigram_table = {}
for trigram in trigrams:
    first_two = (trigram[0], trigram[1])  # First two words as key
    third_word = trigram[2]               # Third word as value

    if first_two not in trigram_table:
        trigram_table[first_two] = []
    trigram_table[first_two].append(third_word)

# Improved text generation with trigrams


def generate_better_text(start_words, num_words):
    if len(start_words) != 2:
        return "Need exactly 2 starting words for trigram model"

    start_key = tuple(start_words)
    if start_key not in trigram_table:
        return f"Word pair {start_words} not found in training data"

    result = list(start_words)
    current_pair = start_key

    for _ in range(num_words - 2):
        if current_pair in trigram_table:
            next_words = trigram_table[current_pair]
            next_word = random.choice(next_words)
            result.append(next_word)
            # Update current pair: remove first word, add new word
            current_pair = (current_pair[1], next_word)
        else:
            break

    return " ".join(result)


# Test improved generation
print("\nImproved text with trigrams:")
print("-" * 30)

# Try some two-word starts from your text
two_word_starts = [("it", "is"), ("she", "speaks"),
                   ("her", "eye"), ("o", "that")]
for start in two_word_starts:
    if start in trigram_table:
        improved_text = generate_better_text(list(start), 12)
        print(f"Starting with '{start[0]} {start[1]}':")
        print(improved_text)
        print()
