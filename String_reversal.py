word = "SMILEY"
word_out = list(word)
last_index = len(word) - 1

for i in range(last_index):
    word_out[i], word_out[last_index - i] = word[last_index - i], word[i]

print(''.join(word_out))
