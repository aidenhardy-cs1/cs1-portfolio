#UsernameAndPassword.py


"""This program reads a text file and uses that database to log in users."""



users = []
passwords = []

with open("usernamesAndPasswords-2.text", mode = "r") as usernamesAndPasswords:
    for record in usernamesAndPasswords:
        user, pas = record.split()
        
        users.append(user)
        passwords.append(pas)
    
    username = input("Username: ")
    
    if username in users:
        index = users.index(username)
        password = input("Password: ")
        
        
        if password == passwords[index]:
            print("Login successful.")
        
        
        else:
            print("Invalid password.")
    
    
    else:
        print(f"{username} is not found.")
