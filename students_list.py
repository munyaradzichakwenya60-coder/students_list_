Students=["Menelisi S Ngwenya","Cecilia Zhou","Munyaradzi chakwenya","Musawenkosi Dube","Lungile Mhlope","Thabo Tshabangu","Simphiwe Mudiwa","Pelagia Svare","Fadzai Mumbariki","Mgcini. Shaun. Moyo","Bandile Tyrone Madonko","Maqhawe T Ngwenya","Brenda Moyo","Mehluli Ncube","Nkosinathi Phuti","Sambulo Ndebele","Clayton Kumire","Jaleel Hove","Ngqabutho Rich Manana","Thembelihle Ncube"]
name = input("what is your name? ")
if name in Students:
    print("You are number " + str(Students.index(name) + 1) + " on the list.")
else:
    print("Name not found.")