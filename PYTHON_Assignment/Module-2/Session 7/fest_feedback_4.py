def analyse(text):
    if text == "":
        print("No words found")
        return

    text = text.lower()

    for ch in ",.!?":
        text = text.replace(ch, "")

    words = text.split()

    if len(words) == 0:
        print("No words found")
        return

    word_freq = {}

    for word in words:
        if word in word_freq:
            word_freq[word] += 1
        else:
            word_freq[word] = 1

    highest_count = 0
    top_word = ""

    stop_words=["the","and","was","a","is","to"]

    for word, count in word_freq.items():
        if word not in stop_words:
            if count > highest_count:
                highest_count = count
                top_word = word

    print("Total words:", len(words))
    print("Unique words:", len(word_freq))
    print("Top word:", top_word)
    print("Count:", highest_count)


text = input("Enter your comment: ")

analyse(text)