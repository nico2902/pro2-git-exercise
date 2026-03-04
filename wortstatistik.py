def word_stat(text):
    words = text.lower().split()
    result = {}

    for word in words:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1

    return result


l_input = "Der Tag begann sehr gut! Der Morgen war schön."
print(word_stat(l_input))
