import datetime
import random

from polite import *

def say_hi(): #nieko nepriima, nieko negrazina
    print("hi :)")

say_hi()
say_hi()
say_hi()
say_hi()
say_hi()
say_hi()

def say_hi_to(name): #kazka priima, nieko negrazina
    print(f'hi {name}')

vardas = "Jokūbas"
say_hi_to(vardas)

say_hi_to("Jonas")
say_hi_to("Veronika")


# print(round(4.45))
# print(round(4.51))
# print(math.ceil(4.2))
# print(math.floor(4.9))

def sim_pi(): #nieko nepriima, kazka grazina
    return 3.1415
val = sim_pi()
print(val)
print(sim_pi())

rnd_num = random.randint(4,14)

def sumavimas(a, b): #kazka priima, kazka grazina

    return a + b

result = sumavimas(641554,38144)
print(result)

def make_initials(name, surname):
    return (name[0] + surname[0]).upper()

initials = make_initials('naglis', 'Mockevicius')
print(initials)


def make_initials_v2(txt):#"Joana Jaterina Mažena Jokubov
    parts = txt.split()
    init = ""
    for pt in parts:
        init += pt[0]
    return init.upper()

print(make_initials_v2("Joana Jaterina Mažena Jokubov"))

def calc_age(birth_year = datetime.date.today().year):
    return datetime.date.today().year - birth_year

year = 2000
print(calc_age())

def print_info(name="", surname="", birth_year = 0):
    print(f'Mano vardas yra {name}, pavarde {surname}. Gimimo metai {birth_year}')

print_info("Naglis", "Mockevicius", 1990)
print_info(surname="Mockevicius", birth_year=1990)

def generate_rnd_str(length):
    symbols = "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
    text = ""
    for i in range(length):
        text += symbols[random.randint(0,len(symbols) -1)]
    return text

rnd_text = generate_rnd_str(10)

for i in range(20):
    print(generate_rnd_str(10))


def print_col(txt):
    for i in txt:
        print(i)

print_col(generate_rnd_str(10))
print_col("Naglis")


def be_polite():
    hi_morning()
    hi_day()
    hi_evening()
    hi_night()

be_polite()



# def make_coffe():
#     check_coin_val()
#     check_water()
#     check_ingredients()  [suggar, milk, coffee]
#     if True True and True:
#         heat_water()
#         heat_milk()
#         add_ingredients()

