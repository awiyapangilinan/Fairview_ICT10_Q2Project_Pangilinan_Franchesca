from pyscript import document, display



def varsity(e):
    club_members=['Zoey Ledres', 'Aaliyah Pangilinan', 'Cheree Mendoza', 'Therese Reyes', 'Jilliane Tech', 'Jericho Magsalin']


    first_name = document.getElementById("fname").value
    last_name = document.getElementById("lname").value

    full_name = first_name + " " + last_name

    is_member = full_name in club_members
    message = {
        True: f"Congratulations {full_name}! You are now part of Volleyball Varsity.",
        False: f"Sorry {full_name}, your name is not part of the list."
    }

    document.getElementById("output").innerHTML = message[is_member]