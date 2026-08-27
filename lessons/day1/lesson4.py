name = input("Enter your name: ")
age = input("Enter your age: ")
gender = input("Enter your gender: ").lower()

if gender == "male":
    print(name, 'you are a boy')
else:
    print(name, 'you are a girl')
