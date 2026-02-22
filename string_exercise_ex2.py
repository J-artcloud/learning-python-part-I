#word counter 
sentence = 'python is an amazing programming language'
num_of_words = len(sentence.split())
num_of_char = sentence.count("")
num_of_a = sentence.count('a')
print(f'There are {num_of_words} words in the \'{sentence}\'')
print(f'There are {num_of_char} characters in \'{sentence}\'')
print(f'There are {num_of_a} a\'s in \'{sentence}\'')