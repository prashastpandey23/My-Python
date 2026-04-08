# importing random characters
import random
#defining characters
special_characters = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "/", "?", "<", ">", "~", "`", "|", "{", "}", "[", "]", ";", ":", ",", ".", "\"", "'"]
numbers = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
alphabets = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z",
             "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
n = int(input("Enter the length of the password: "))
if n < 6:
    print("Password should be at least 6 characters long.")
    exit()
if n > 20:
    print("Password should be at most 20 characters long.")
    exit()
password = []
#generating password
for i in range(n):
    password.append(random.choice(special_characters + numbers + alphabets))
#joining the list to form a string
password = "".join(password)
print("Your password is: ", password)