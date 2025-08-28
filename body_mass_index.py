import colorama
from colorama import Fore,Back
colorama.init(autoreset=True)
print(23*"= ",Fore.YELLOW+"BODY MASS INDEX",23*"= ")
while True:
    try:
        height=float(input("ENTER YOUR HEIGHT IN (CM) : "))
        weight=float(input("ENTER YOUR WEIGHT IN (KG) : "))
        if height<=0 or weight<=0:
            print(Fore.RED+"ENTER VALID DIGITS ..❌")
            continue
        height=height/100
        BMI=weight/(height*height)
        print(Fore.GREEN+f"YOUR BPDY MASS INDEX IS : {BMI}")
        if (BMI>0):
            if (BMI<=16):
                print(Fore.YELLOW+"you are severerly under weight....")
            elif (BMI<=18):
                print(Fore.YELLOW+"YOU ARE UNDER WEIGHT..")
            elif (BMI<=25):
                print(Fore.YELLOW+"YOU ARE HEALTHY..😊 😊")
            elif (BMI<=30):
                print(Fore.YELLOW+"YOU ARE OVERWEIGHT..")
            else:
                print(Fore.YELLOW+"YOU ARE SEVERERLY OVERWEIGHT..☹️")
        else:
            print(Fore.RED+"ENTER VALID DETAILS..❌ ❌")
    except ValueError:
        print(Fore.YELLOW+"ENTER DIGITS ONLY...❌❌")    
        continue
    choice=input("DO YOU WANT TO CHECK AGAIN (Y/N) : ").lower()
    if choice.lower()=="n":
        print(Fore.GREEN+"THANK YOU😊!! STAY HEALTHY..🏋️‍♀️  🏋️‍♀️")
        break