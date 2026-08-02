text = """
Nepal is a beautiful country. Nepal has Mount Everest.
Everest is the highest mountain in the world. Many tourists visit Nepal every year to see Everest and other mountains.
Nepal is known for its mountains and natural beauty.
"""


def word_frequency(text):
    import string

    cleaned = ""
    for char in text:
        if char in string.punctuation:
            cleaned += " "
        else:
            cleaned += char

    words = cleaned.lower().split()

    freq = {}
    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1

    sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    print("Top 3 words:")
    for word, count in sorted_words[:3]:
        print(f"{word}: {count} times")


word_frequency(text)
