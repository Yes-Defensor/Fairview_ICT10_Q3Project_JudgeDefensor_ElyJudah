from pyscript import document
#to where the page will get its player list like predeterminded 1- 27
team_rosters = {
    "Ruby": ["Escudero","Adler","Tolentino","Ong","Matthis","Daneil","DeFateh",
             "James","Lamelo ball","Go","Hontiveros","CopperFlag","LeGredo","LebronJames",
             "Padilla","Enzo","Miguel","Vaughn","Ethan","Gab","Lance",
             "Alvarez","Geoffery","Ely","Hendrich","Pain","Judge","Judah"],
    "Emerald": ["Matthew","Booker","Clark","AnthonyDavis","Evans","Foster","Gray","Hughes",
                "Johnson","Kelly","Lewis From superman","Martin","Nelson","Owens","Parker","Quinn",
                "Roberts","Stewart ong","Turner","Underworld","Queso","WhiteBlackAndBlue","Young old man",
                "Zimmerman","Cole","Diaz","Flores","Gomez"],
    "Sapphire": ["Adams","Brooks","Carter","Diaz","Edwards","Fisher","Gonzalez","Hernandez",
                 "Iverson","Jackson","Knight","Lopez","Mitchell","Nash","Ortiz","Perez",
                 "Quintana","Ramirez","Sanders","Taylor","Upton","Valdez","Williams",
                 "Xavier","Yates","Zamora","Chavez","Delgado"],
    "Topaz": ["Armstrong","Barnes","Chapman","Douglas","Ellis","Franklin","Grant","Hall",
              "Instagram","Jocab","KeAller","Mowson","Marris","Proton","Owens","Pricey",
              "Quincy","Robinson","Scott","Thomas","Ulrich","Vega","Walker","Xu",
              "Youngman","Shimmer","Cooker","Danielys"]
}
#to check what u inputed for ur team like if u put ruby then green hornets will appear
team_map = {
    "Ruby": "Green Hornets",
    "Emerald": "Red Bulldogs",
    "Sapphire": "Yellow Tigers",
    "Topaz": "Blue Bears"
}
#same as line 22 but with pictures
team_images = {
    "Ruby": "Green.png",
    "Emerald": "Red.png",
    "Sapphire": "Yellow.png",
    "Topaz": "Blue.png"
}
#defines the password and checks for conditions like is it lower? or is it higher does it also have digits?
def valid_password(password):
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    return len(password) >= 6 and has_lower and has_upper and has_digit
#checks the username letter count
def valid_username(name):
    return len(name) >= 7
#gets the name, password  and team values what u putted on the inputs
def Signup(event=None):
    name = document.querySelector("#name").value
    password = document.querySelector("#password").value
    team_choice = document.querySelector("#team").value
    #checks if name and password are correct so it could get the image and the team or else nothing
    if valid_username(name) and valid_password(password):
        #makest the button hidden at 1st but after the condition returns valid then removes the hidden attribute
        document.querySelector("#seatwork").classList.remove("hidden")
        img_url = team_images[team_choice]
        img_element = document.createElement("img")
        img_element.src = img_url
        img_element.alt = f"{team_choice} mascot"
        img_element.style.width = "200px"
        container = document.querySelector("#teamImage")
        container.innerHTML = ""
        container.appendChild(img_element)
        team_btn = document.querySelector("#teamBtn")
        team_btn.setAttribute("data-username", name)
        team_btn.setAttribute("data-team", team_choice)
    else: # for the else if condition arent met
        document.querySelector("#output").innerText = "❌ Invalid signup. Username must be ≥7 chars, password must have uppercase, lowercase, number, and ≥6 chars."
#just restates what u answered in the seatwork checker then allows you to click the check players
def CheckSeatwork(event=None):
    reg = document.querySelector("#registration").value
    med = document.querySelector("#medical").value
    result = f"Registration: {reg}\nMedical Clearance: {med}"
    document.querySelector("#seatworkResult").innerText = result
    document.querySelector("#teamBtn").classList.remove("hidden")
#defines it
def ShowTeam(event=None):
    user_name = document.querySelector("#teamBtn").getAttribute("data-username")
    team_choice = document.querySelector("#teamBtn").getAttribute("data-team")
    roster = team_rosters[team_choice]
    formatted = f"Team {team_choice} ({team_map[team_choice]})\n\n"
    formatted += "\n".join([f"{i+1}. {p}" for i, p in enumerate(roster)]) + f"\n{len(roster)+1}. {user_name}"
    document.querySelector("#output").innerText = formatted
#basically code just shows the list from 1 to 27 getting the list in the code team roosters