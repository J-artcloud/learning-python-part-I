#Cheking validity of a password
correct_username = 'admin'
correct_password = 'password123'
username = input('Enter your username: ')
password = input('Enter your password: ')
if correct_password == password and correct_username == username:
    print('Authorization granted!')
else:
    print('Invalid passsword or username pls try again!')