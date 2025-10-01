from Line_manager import BookingSystem
from colorama import Fore, Style
import os
import sys
import time

def clear():
    os.system("cls" if os.name == "nt" else "clear")

book = BookingSystem(20,100)
def main():
    while True:
        print(Fore.RED + "\n1."+ Style.RESET_ALL + " Add customer")
        print(Fore.RED + "2."+ Style.RESET_ALL + " Serve customer")
        print(Fore.RED + "3."+ Style.RESET_ALL + " Show queue")
        print(Fore.RED + "4."+ Style.RESET_ALL + " Show next customer")
        print(Fore.RED + "5."+ Style.RESET_ALL + " Show tickets left")
        print(Fore.RED + "6."+ Style.RESET_ALL + " Exit")
        try:
            choice = int(input(Fore.BLUE + "Choose: " + Style.RESET_ALL))
        except ValueError :
            print("Invalid input please Enter a digit ")
            time.sleep(2)
            continue

        clear()
        if choice == 1:
            name = input("Enter name: ")
            if book.enqueue(name):
                print("Customer added to the queue")
            else:
                print("Line is full")
            time.sleep(2)
        elif choice == 2:
            served_customer = book.dequeue()
            if served_customer:
                for dots in range(1, 5):
                    print(f"\rServing {served_customer}{'.' * dots}", end="")
                    sys.stdout.flush() 
                    time.sleep(0.5)
        elif choice == 3:
            book.display_line()
            time.sleep(2)
        
        elif choice == 4:
            print("Next customer: " + book.peek())
            time.sleep(2)
        
        elif choice == 5:
            print("Tickets left: " , book.ticketsLeft())
            time.sleep(2)
        
        elif choice == 6:
            for dots in range(1,5):
                print(f"\rExiting the program {'.' * dots}",end="")
                sys.stdout.flush()
                time.sleep(0.5)
            break


if __name__ == "__main__":
    main()