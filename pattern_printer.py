#star pattern
max_star = int(input('enter your max num of stars: '))
for row in range (max_star):
    for column in range(row):
        print('*', end='')
    print()
for row in range((max_star - 1), 0 ,-1):
    for column in range (row):
        print('*', end = '')
    print()