#exercise one :name formater 
#get full name and format it properly
full_name = 'jOhN dOe'
full_name = full_name.lower()
full_name =full_name.split()
first_name = full_name[0].title()
last_name = full_name[1].title()
print(f'first_name: {first_name} and last_name: {last_name}')

