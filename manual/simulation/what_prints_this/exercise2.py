from datetime import datetime

if __name__ == "__main__":
    birthday = datetime.strptime(
        "1950-10-02", "%Y-%m-%d"
    )  # Es la fecha del primer comic de Carlitos y snoopy

    if int(birthday.strftime("%m")) == 10 and int(birthday.strftime("%d")) == 2:

        print("Feliz cumpleaños")
    if int(datetime.now().strftime("%Y")) - 75 > int(birthday.strftime("%Y")):

        print("Guau tiene mas de 75 años")

    if int(birthday.strftime("%m")) <= 2 and int(birthday.strftime("%m")) == 12:

        print("Cumples años en invierno")
