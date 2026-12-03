#UserInformation.py


"""This program takes information from the user with a class and
returns the information in a more neat format."""



class UserInformation:
    """UserInformation class will be used to store and print
    the user's first and last name, street adress, town, state,
    and email."""
    
    def __init__(self, FirstName, LastName, StreetAddress, Town, State, Email):
        self.FirstName = FirstName
        self.LastName = LastName
        self.StreetAddress = StreetAddress
        self.Town = Town
        self.State = State
        self.Email = Email
    
    
    def DisplayName(self):
        FirstName = self.FirstName.upper()
        LastName = self.LastName.upper()
        
        print(f"{LastName}, {FirstName}")
        
        
    def DisplayAddress(self):
        StreetAddress = self.StreetAddress.upper()
        Town = self.Town.upper()
        State = self.State.upper()
        Email = self.Email
        
        print(StreetAddress)
        print(f"{Town}, {State}")
        print(Email)


stop = input("Enter STOP to end. Press any key + ENTER to continue: ").lower()

while stop != "stop":
    name1 = input("Enter your first name: ")
    name2 = input("Enter your last name: ")
    street = input("Enter your street address: ")
    city = input("Enter your town: ")
    sta = input("Enter your state: ")
    emailAddress = input("Enter your email address: ")
    
    user = UserInformation(name1, name2, street, city, sta, emailAddress)
    
    counter = 1
    print(f"\nUser {counter}:")
    counter += 1
    
    user.DisplayName()
    user.DisplayAddress()
    
    stop = input("Enter STOP to end. Press any key + ENTER to continue: ").lower()



