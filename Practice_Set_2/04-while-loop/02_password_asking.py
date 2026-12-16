#Write a program that keeps asking the user to enter a password until they enter the correct one.

password = "qwerty123"

entered_password = input("Please Your Password: ")

while (entered_password != password):
    entered_password = input("Wrong Password! Please Enter Your Password Again: ")

print("You Have Successfully Login")

    