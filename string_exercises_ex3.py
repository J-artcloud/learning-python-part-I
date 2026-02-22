#simple Cipher 
message = 'Hello'
cipher_word = ''
alphabet = 'abcdefghigklmnopqrstuvwxyz'

for i in range(len(message)):
    if message.lower()[i] == 'z ' :
        cipher_word += 'a'
    for j in range(len(alphabet)):
        if message.lower()[i] == alphabet[j]:
            cipher_word += alphabet[j+1]

print(f'The cipher word of {message} is {cipher_word.title()}')
        
        
       