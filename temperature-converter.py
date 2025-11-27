print("_______TEMPERATURE CONVERTER________")


def c2k(x):
    y=x+273
    return y

def c2f(x):
    y=((x/100)*180)+32
    return y

def k2c(x):
    y=x-273
    return y

def k2f(x):
    y=((x-273)/100)*180 +32
    return y

def f2c(x):
    y=((x-32)*100) /180
    return y

def f2k(x):
    y=(((x-32)*100)/180)+273
    return y
    

while True:
    print("WHICH CONVESION DO YOU WANT TO PERFORM? ")

    print("1.celsius to kelvin")
    print("2.celsius to fahrenheit")
    print("3.kelvin to celsius")
    print("4.kelvin to fahrenheit")
    print("5.fahrenheit to celsius")
    print("6.fahrenheit to kelvin")

    choice=int(input("Enter your conversion choice:"))

    if choice==1:
        celsius=int(input("enter celsius :"))
        print(celsius,"°C =",c2k(celsius),"K")

    elif choice==2:
        celsius=int(input("enter celsius:"))
        print(f"{celsius}°C = {c2f(celsius)} F")

    elif choice==3:
        kelvin=int(input("enter kelvin :"))
        print(f"{kelvin} K = {k2c(kelvin)} °C")

    elif choice==4:
        kelvin=int(input("enter kelvin :"))
        print(f"{kelvin} K = {k2f(kelvin)} F")

    elif choice==5:
        fahrenheit=int(input("Enter fahrenheit :"))
        print(f"{fahrenheit} F = {f2c(fahrenheit)} °C")

    elif choice==6:
        fahrenheit=int(input("Enter fahrenheit :"))
        print(f"{fahrenheit} F = {f2k(fahrenheit)} K")

    else:
        print("INVALID CHOICE!!!")

    again=input("Do you want to do it again?(y/n)")
    if again!="y":
        break



