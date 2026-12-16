feedback='''
The college fest was amazing and full of fun.
The music was great and the food was delicious.
I enjoyed the dance show and beautiful decorations.
The students were friendly and helpful.
The event was well organised and exciting.
I loved the games and enjoyed every moment.
The college fest was a wonderful experience.'''

char_freq={}

for ch in feedback:
    if ch.isalpha():
        if ch in char_freq:
            char_freq[ch]+=1
        else:
            char_freq[ch]=1

for ch in sorted(char_freq):
    print(ch, ":", char_freq[ch])