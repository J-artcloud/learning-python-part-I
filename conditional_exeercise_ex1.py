#Assigning Grades
score = 85
if score <=100 and score>=90:
    if (100 - score)<= 5 and (100 - score)>=0:
            print('A- grade')
    else : 
        print('A+ grade')
elif score <= 89 and score>=80:
    if (89 - score)<= 5 and (89 - score)>=0:
        print('B- grade')
    else : 
        print('B+ grade')
elif score <= 79 and score>=70:
    if (79 - score)<= 5 and (79 - score)>=0:
        print('C- grade')
    else : 
        print('C+ grade')
elif score <= 69 and score>=60:
    if (69 - score)<= 5 and (69 - score)>=0:
        print('D- grade')
    else : 
        print('D+ grade')
else:
    print('F grade')
        
