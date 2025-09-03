fruit=input("enter ur  choice of fruit:").strip().title()
'''.strip().title() on input to make input case-insensitive and trim spaces'''
if fruit=="Oranges":
    print(f"{fruit} are 50 per kg")
elif fruit=="Apples":
    print(f"{fruit} are 120 per kg")
elif fruit=="Bananas":
    print(f"{fruit} are 40 per dozen")
elif fruit=="Cherries":
    print(f"{fruit} are 600 per kg")
else:
    print(f"sorry,we are out of {fruit}")
