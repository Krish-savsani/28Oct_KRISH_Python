feedback="""
The college fest was amazing and full of fun.
The music was great and the food was delicious.
I enjoyed the dance show and beautiful decorations.
The students were friendly and helpful.
The event was well organised and exciting.
I loved the games and enjoyed every moment.
The college fest was a wonderful experience.
"""

text = feedback.lower()

for ch in ",.!?":
    text = text.replace(ch, "")

words = text.split()

word_freq = {}

for word in words:
    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1

for word, count in word_freq.items():
    if count >= 2:
        print(word, ":", count)