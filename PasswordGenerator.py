import random, string

upper = string.ascii_uppercase
lower = string.ascii_lowercase
number = string.digits
special = ["@", "#", "$", "%", "^", "&", "*"]

characters = []
password = ""

length = int(input("How many characters would you like your password to be? "))
print("Would you like your password to include…")
upper_lower_Char = str(input("Uppercase and Lowercase characters (Y/N): ")).upper()

while upper_lower_Char != "Y" and upper_lower_Char != "N":
  upper_lower_Char = str(input("Uppercase and lowercase characters (Y/N): ")).upper()

if upper_lower_Char == "Y":
  characters.append(upper)
  characters.append(lower)
else:
  pass
Num = str(input("Numbers: ")).upper()

while Num != "Y" and Num != "N":
  Num = str(input("Uppercase and lowercase characters (Y/N): ")).upper()

if Num == "Y":
  characters.append(number)
else:
  pass

specialChar = str(input("Special characters: ")).upper()

while specialChar != "Y" and specialChar != "N":
  specialChar = str(input("Uppercase and lowercase characters (Y/N): ")).upper()

if specialChar == "Y":
  characters.append(special)
else:
  pass


for num in range(1, length + 1):
  character = random.choice(characters)
  password += random.choice(character)
print(password)