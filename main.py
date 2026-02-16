from pyscript import display
from js import document

# countdown for thecharacter requirement 
def checkUsername():
   
    username = document.getElementById("username").value
    countdown_div = document.getElementById("countdown-username")
    # this to calculate remoaining characters neededd
    remaining = 5 - len(username)
    
    if remaining > 0:
        countdown_div.textContent = f"{remaining} more characters needed"
    else:
        countdown_div.textContent = "requirement met"

#  creation and validation
def create_account(event):
    # get username and password inputs 
    username = document.getElementById("username").value
    password = document.getElementById("password").value
    # Get the output 
    output = document.getElementById("output1")
    
    output.innerHTML = ""

    # checks if username or password is empty
    if username == "" or password == "":
        display("make sure all fields aren't empty", target="output1")
        return

    # validate username length
    user_length = len(username)
    if user_length < 7:
        userremain = 7 - user_length
        output.innerHTML = f'Username requires {userremain} more characters'
        return

    # Validate password length 
    pass_length = len(password)
    if pass_length < 10:
        passremain = 10 - pass_length
        output.innerHTML = f'Password requires {passremain} more characters'
        return
    
    # Check that password contains both letters and numbers
    letter = any(c.isalpha() for c in password)
    number = any(c.isdigit() for c in password) 
    if not letter or not number:
        output.innerHTML = 'Password must contain at least one letter and one number'
        return  
    
    output.innerHTML = 'Account created'