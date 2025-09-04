str = "Welcome to Python Programming Language"

words = str.split(" ") #['Welcome', 'to', 'Python', 'Programming', 'Language']
print(words)

words = words[-1::-1]
print(words) #['Language', 'Programming', 'Python', 'to', 'Welcome']

outputstr = " ".join(words)
print(outputstr) # Language Programming Python to Welcome

