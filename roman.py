def single_digit_roman(num):
    if int(num) < 4:
        print("I" * int(num))
    elif int(num) == 4:
        print("IV")
    elif int(num) == 5:
        print("V")
    elif int(num) < 9 and int(num) > 5:
        print("V" + "I" * (int(num) - 5))
    elif int(num) == 9:
        print("IX")

def double_digit_roman(num):
    if int(num) < 40:
        print("X" * (int(num) // 10) + single_digit_roman(int(num) % 10))
    elif int(num) == 40:
        print("XL")
    elif int(num) < 90 and int(num) > 50:
        print("L" + "X" * ((int(num) - 50) // 10) + single_digit_roman(int(num) % 10))
    elif int(num) == 90:
        print("XC")

def triple_digit_roman(num):
    if int(num) < 400:
        print("C" * (int(num) // 100) + double_digit_roman(int(num) % 100))
    elif int(num) == 400:
        print("CD")
    elif int(num) < 900 and int(num) > 500:
        print("D" + "C" * ((int(num) - 500) // 100) + double_digit_roman(int(num) % 100))
    elif int(num) == 900:
        print("CM")

def four_digit_roman(num):
    if int(num) < 4000:
        print("M" * (int(num) // 1000) + triple_digit_roman(int(num) % 1000))
    elif int(num) == 4000:
        print("MMMM")


try:
    num = int(input("Enter a number: "))
except ValueError:
    print("Invalid input. Please enter a valid integer.")

if int(num) < 0:
    print("Please enter a non-negative integer.")

if int(num) < 10:
    single_digit_roman()
elif int(num) < 100:       
    double_digit_roman()
elif int(num) < 1000:
    triple_digit_roman()
elif int(num) < 4000:
    four_digit_roman(num)    
else:
    print("Please enter a number less than 4000.")