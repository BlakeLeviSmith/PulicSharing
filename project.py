import sys
import os
import random

def main():
    if greeting():
        pass
    else:
        Make_accout()
        pass

    accout = account_find()

    while True:
        action = get_action()

        match action:
            case "1":
                if accout_services(accout):
                    break
                else:
                    pass
            case "2":
                if debit_card_services(accout):
                    break
                else:
                    pass
            case "3":
                if credit_services(accout):
                    break
                else:
                    pass
            case "4":
                if large_loan_services(accout):
                    break
                else:
                    pass
            case "5":
                if deposit_withdraw(accout):
                    break
                else:
                    pass
            case "6":
                if check_bal(accout):
                    break
                else:
                    pass
            case "7":
                if pass_time(accout):
                    break
                else:
                    pass
            case "8":
                if Check_dues(accout):
                    break
                else:
                    pass
            case "9":
                sys.exit("\nThank you for coming")
            case _:
                print("No option found")
                pass






def greeting():
    while True:
        Hello = input("Hello, Welcome to Blake's Bank. Do you have an accout with us? ")
        if Hello.lower().strip() == "yes":
            return True
        if Hello.lower().strip() == "no":
            return False
        else:
            print("\nPlease answer yes or no", end="\n\n")




def Make_accout():
    while True:
        yes_or_no = input("\nWould you like to make an account? ")
        if yes_or_no.lower().strip() == "yes":
            break
        if yes_or_no.lower().strip() == "no":
            sys.exit("\nThank you for coming")
        else:
            print("\nPlease answer yes or no")
    while True:
        Accout_name = input("\nWhat would you like to name the account? ")
        if Accout_name == "" or Accout_name == None:
            print("\nPlease enter valid accout name")
        else:
            try:
                open(Accout_name)
                print("\nThis accout name is taken")
                pass
            except FileNotFoundError:
                pass
                break
    while True:
        accout_type = input("\nWhat type of accout will this be?\nOption 1: Savings\nOption 2: Checking\n").strip().lower()
        match accout_type:
            case "savings"|"saving"|"save"|"option 1"|"1"|"option1":
                accout_type = "savings"
                break
            case "checking"|"checkings"|"check"|"option 2"|"option2"|"2":
                accout_type = "checking"
                break
            case _:
                pass

    with open(Accout_name, "w") as file:
        file.write(f"{accout_type}\nmoney = 0\ncard = 0\ncredit = 0\nloan = 0\ntime=0")
    print("\nAccount created. Thank you!")




def get_action():
    while True:
        a = input("\nWhat would you like to do?"+
            "\nOption 1: Open another account or close account"+
            "\nOption 2: Add debit card to account or remove card"+
            "\nOption 3: Open or pay on a line of credit"+
            "\nOption 4: Take out or pay back large loan"+
            "\nOption 5: Make deposit or withdraw"+
            "\nOption 6: Request Current balance"+
            "\nOption 7: Pass time"+
            "\nOption 8: Check credit and loan dues"+
            "\nOption 9: Leave"+
            "\nPlease respond with option number\n").lower().strip()
        match a:
            case "option 1"|"option1"|"open account"|"Open another account"|"close account"|"close another account"|"close"|"open"|"1"|"Open another account or close account"|"Option 1: Open another account or close account":
                a = "1"
                return a
            case "option 2"|"option2"|"add card"|"add debit card"|"add debit"|"add another debit card"|"remove card"|"remove debit card"|"remove debit"|"2"|"Add debit card to account or remove card"|"Option 2: Add debit card to account or remove card":
                a = "2"
                return a
            case "option 3"|"option3"|"open a line of credit"|"open credit"|"open credit card"|"open line"|"close a line of credit"|"close credit"|"close credit card"|"close credit"|"3":
                a= "3"
                return a
            case "option 4"|"option4"|"loan"|"take out loan"|"pay loan"|"pay back loan"|"pay on loan"|"pay back on loan"|"pay on large loan"|"pay back on large loan"|"take out large loan"|"Option 4: Take out large loan"|"4":
                a="4"
                return a
            case "option 5"|"option5"|"make deposit or withdraw"|"deposit"|"withdraw"|"make deposit"|"make withdraw"|"take deposit"|"5"|"Option 5: Make deposit or withdraw":
                a="5"
                return a
            case "option 6"|"option6"|"request balance"|"check balance"|"request current balance"|"check current balance"|"6"|"Option 6: Request Current balance":
                a="6"
                return a
            case "option 7"|"option7"|"pass time"|"skip time"|"fastfoward time"|"7"|"Option 7: Pass time":
                a="7"
                return a
            case "option 9"|"option9"|"quit"|"leave"|"none"|"9"|"Option 9: Leave":
                a="9"
                return a
            case "option 8"|"option8"|"check loan"|"check credit"|"check loan dues"|"check credit dues"|"check loan and credit dues"|"check loan or credit dues"|"check credit or loan dues"|"8":
                a="8"
                return a

            case _:
                print("\nInvalid response. Try just entering option number")
                pass


def account_find():
    while True:
        try:
            accoutname=input("\nPlease verify account name ")
            with open (accoutname) as file:
                file.read
                return(accoutname)
        except FileNotFoundError:
            print("\nNo accout name found")
            sys.exit()



def accout_services(n):
    while True:
        choice = input("\nWould you like to open or close an account? ")
        if choice.lower().strip()=="open":
            while True:
                Accout_name = input("\nWhat would you like to name the account? ")
                if Accout_name == "" or Accout_name == None:
                    print("\nPlease enter valid accout name")
                else:
                    try:
                        open(Accout_name)
                        print("\nThis accout name is taken")
                        pass
                    except FileNotFoundError:
                        break
                    return(True)
            while True:
                accout_type = input("\nWhat type of accout will this be?\nOption 1: Savings\nOption 2: Checking\n").strip().lower()
                match accout_type:
                    case "savings"|"saving"|"save"|"option 1"|"1"|"option1":
                        accout_type = "savings"
                        break
                    case "checking"|"checkings"|"check"|"option 2"|"option2"|"2":
                        accout_type = "checking"
                        break
                    case _:
                        pass

            with open(Accout_name, "w") as file:
                file.write(f"{accout_type}\nmoney = 0\ncard = 0\ncredit = 0\nloan = 0\ntime=0")
                print("\nAccount created. Thank you!")
            return(False)

        if choice.lower().strip()=="close":
            os.remove(n)
            print("\nAccount sucessfully closed")
            break
        else:
            print("Please respond with open or close")

    return True



def number():
    m = random.randint(0, 9)
    return m



def debit_card_services(n):
    while True:
        choice = input("\nWould you like to close or open a card? ").strip().lower()
        if choice == "open":
            with open (n, "r") as file:
                data = file.readlines()
            if data[2]== "card = 1\n":
                print("\nAccount already has card")
                return False
            else:
                data[2] = "card = 1\n"

            with open (n, "w") as file:
                file.writelines(data)

            a =number()
            b = number()
            c = number()
            d = number()
            card_number = f"{a}{b}{c}{d}"
            print (f"\nYour card number is {card_number}")
            return False

        if choice == "close":
            with open (n, "r") as file:
                data = file.readlines()
            if data[2]== "card = 0\n":
                print("Account has no card")
                return False

            else:
                data[2] = "card = 0\n"

            with open (n, "w") as file:
                file.writelines(data)
            print("Card sucessfully closed")
            return False



def credit_services(n):
    score = credit_score(n)
    with open (n, "r") as file:
        data = file.readlines()
    money = data[1].replace("\n","")
    money = money.replace("money = ", "")
    money = int(money)
    try:
        credit_lim = money * score
    except TypeError:
        print("\nYou have no money so credit is unavalible")
        return False
    choice = input("\nWould you like to open a line of credit or pay dues? ").strip().lower()

    if choice == "pay dues" or choice == "pay" or choice == "pay credit" or choice =="pay back money":
        cred = outstanding_credit(n)
        while True:
            pay = input("\nHow much would you like to pay? ").strip().lower()
            try:
                pay = int(pay)
                break
            except TypeError:
                print("\nPlease enter number")
                pass
        with open (n, "r") as file:
            data2 = file.readlines()
        mon = data2[1].replace("\n","")
        mon = mon.replace("money = ", "")
        mon = int(mon)
        if pay>mon:
            print("\nYou cannot pay more than account balance")
            return False
        if cred == 0:
            print("\nYou have no outstanding dues")
            return False
        if pay>cred:
            print(f"\nYou only have {cred}$ in dues remaining. You cannot pay more than dues")
            return False
        mon-=pay
        mon = f"money = {mon}\n"
        cred-=pay
        cred = f"credit = {cred}\n"
        data2[3]=cred
        data2[1]=mon
        with open(n, "w") as file:
            file.writelines(data2)
        print("\nPayment Sucessful!")
        return False


    if choice == "open line of credit" or choice == "open credit" or choice == "open line" or choice =="open" or choice == "open credit line" or choice == "open a line of credit":
        while True:
            credit = input("\nHow much credit would you like? ").strip().lower()
            try:
                credit = int(credit)
                break
            except TypeError:
                print("\nPlease enter number")
                pass
        cred = outstanding_credit(n)
        if cred > 0:
            print(f"\nYou may only open 1 credit line at once and you have an outstanidng due of {cred}$")
            return False
        if credit > credit_lim:
            print(f"\nYou have requested more than your credit limit of {credit_lim}")
            return False
        else:
            with open (n, "r") as file:
                data = file.readlines()
            data[3] = f"credit = {credit}\n"
            with open (n, "w") as file:
                file.writelines(data)
            print("\nCredit line opend")
            t = number()
            m = number()
            o = number()
            p = number()
            print(f"\nYour card number is {t}{m}{o}{p}")
            return False
    else:
        print("\nPlease respond with pay or open")
        return False






def large_loan_services(n):
    score = credit_score(n)
    with open (n, "r") as file:
        data = file.readlines()
    money = data[1].replace("\n","")
    money = money.replace("money = ", "")
    money = int(money)
    try:
        loan_lim = money * score * 3
    except TypeError:
        print("\nYou have no current money so a loan can not be offered")
        return False
    choice = input("\nWould you like to get a loan or pay on a existing loan? ").strip().lower()

    if choice == "pay loan" or choice == "pay" or choice == "pay on loan" or choice =="pay back loan" or choice == "pay on a existing loan" or choice == "pay on existing loan":
        loan = outstanding_loan(n)
        while True:
            pay = input("\nHow much would you like to pay? ").strip().lower()
            try:
                pay = int(pay)
                break
            except TypeError:
                print("\nPlease enter number")
                pass
        if pay>money:
            print("\nYou cannot pay more than account balance")
            return False
        if loan == 0:
            print("\nYou have no outstanding loans")
            return False
        if pay>loan:
            print(f"\nYou only have {loan}$ in dues remaining. You cannot pay more than dues")
            return False
        money-=pay
        money = f"money = {money}\n"
        loan-=pay
        loan = f"loan = {loan}\n"
        data[4]=loan
        data[1]=money
        with open(n, "w") as file:
            file.writelines(data)
        print("\nPayment Sucessful!")
        return False


    if choice == "get a loan" or choice == "get loan" or choice =="loan" or choice == "get new loan" or choice == "get a new loan":
        while True:
            loans = input("\nHow much money would you like loaned? ").strip().lower()
            try:
                loans = int(loans)
                break
            except TypeError:
                print("\nPlease enter number")
                pass
        loan = outstanding_loan(n)
        if loan > 0:
            print(f"\nYou may only get 1 loan at once and you have an outstanidng due of {loan}$")
            return False
        if loans > loan_lim:
            print(f"\nYou have requested more than your loan limit of {loan_lim}")
            return False
        else:
            with open (n, "r") as file:
                data = file.readlines()
            data[4] = f"loan = {loans}\n"
            with open (n, "w") as file:
                file.writelines(data)
            print("\nLoan given")
            return False
    else:
        print("\nPlease respond with pay or get")
        return False



def deposit_withdraw(n):
        choice = input("\nWould you like to deposit or withdraw? ").strip().lower()
        if choice=="deposit":
            while True:
                try:
                    numb = input("\nHow much would you like to deposit? ")
                    numb=int(numb)
                    break
                except ValueError:
                    print("\nPlease enter numeric value")
            with open (n, "r") as file:
                data = file.readlines()
            money = data[1].replace("\n","")
            money = money.replace("money = ", "")
            money = int(money)
            money+=numb
            money = f"money = {money}\n"
            data[1]=money
            with open(n, "w") as file:
                file.writelines(data)
            print("\nDeposit Sucessful!")
            return False

        if choice == "withdraw":
            while True:
                try:
                    withdraw = input("\nHow much would you like to withdraw? ")
                    withdraw = int(withdraw)
                    break
                except ValueError:
                    print("\nPlease enter numeric value")
            with open (n, "r") as file:
                data2 = file.readlines()
            mon = data2[1].replace("\n","")
            mon = mon.replace("money = ", "")
            mon = int(mon)
            if withdraw>mon:
                print("\nYou cannot withdraw more than account balance")
                return False
            mon-=withdraw
            mon = f"money = {mon}\n"
            data2[1]=mon
            with open(n, "w") as file:
                file.writelines(data2)
            print("\nWithdraw Sucessful!")
            return False
        else:
            print("\nPlease answer with withdraw or deposit")


def check_bal(n):
    with open (n, "r") as file:
        data = file.readlines()
    balance = data[1].replace("\n","")
    balance = balance.replace("money = ", "")
    balance = int(balance)
    print(f"\nYou currently have {balance} dollars")
    return balance


def check_bal2(n):
    with open (n, "r") as file:
        data = file.readlines()
    balance = data[1].replace("\n","")
    balance = balance.replace("money = ", "")
    balance = int(balance)
    return balance

def pass_time(n):
    try:
        years = input("\nHow many years would you like to skip? ").strip()
        years = int(years)
    except TypeError:
        print("Please enter numeric value")
        return False
    intrest = credit_score(n) - 10
    intrest = intrest * -1
    intrest = intrest * 0.01
    intrest = intrest + 1
    if credit_score(n) == 100:
        intrest = 0.95
    if credit_score(n) == 10:
        intrest = 0.99
    with open (n, "r") as file:
        data = file.readlines()
    if data[0] =="savings\n":
        inc = 1.10
    if data[0] == "checking\n":
        inc = 1.05

    for i in range(years - 1):
        with open (n, "r") as file:
            data = file.readlines()
        balance = check_bal2(n)
        loan = outstanding_loan(n)
        credit = outstanding_credit(n)
        try:
            loan = loan * intrest
            loan = f"{loan}"
            loan, waste = loan.split(".")
            loan = int(loan)
        except TypeError:
            pass
        try:
            credit = credit * intrest
            credit = f"{credit}"
            credit, waste = credit.split(".")
            credit = int(credit)
        except TypeError:
            pass
        loan = f"loan = {loan}\n"
        credit = f"credit = {credit}\n"
        data[3] = credit
        data[4] = loan
        try:
            balance = balance * inc
            balance = f"{balance}"
            balance ,waste = balance.split(".")
            balance = int(balance)
        except TypeError:
            pass
        balance = f"money = {balance}\n"
        data[1]=balance
        data[5]=f"time = {years}"
        with open (n, "w") as file:
            file.writelines(data)
    return False



def Check_dues(n):
    loan = outstanding_loan(n)
    credit = outstanding_credit(n)
    print(f"You have {loan}$ is large loans owed and {credit}$ in credit owed")
    return False



def outstanding_credit(n):
    with open (n, "r") as file:
        data = file.readlines()
    cred = data[3].replace("\n","")
    cred = cred.replace("credit = ", "")
    cred = int(cred)
    return cred

def outstanding_loan(n):
    with open (n, "r") as file:
        data = file.readlines()
    loan = data[4].replace("\n","")
    loan = loan.replace("loan = ", "")
    loan = int(loan)
    return loan


def credit_score(n):
    balance = check_bal2(n)
    loan = outstanding_loan(n)
    credit = outstanding_credit(n)

    if credit + loan > 10*balance:
        return 1
    if credit + loan > 9*balance:
        return 2
    if credit + loan > 8*balance:
        return 3
    if credit + loan> 7*balance:
        return 4
    if credit + loan> 6*balance:
        return 5
    if credit + loan> 5*balance:
        return 6
    if credit + loan> 4*balance:
        return 7
    if credit + loan> 3*balance:
        return 8
    if credit + loan> 2*balance:
        return 9
    if credit + loan> 1*balance:
        return 10
    if credit + loan< balance:
        return 100



if __name__ == "__main__":
    main()
