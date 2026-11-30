#Now this is exercise 3 of python workout, i'm actually enjoying this stuff, it's actaully fun, let's keep going 

def run_timing():
    average_runs = []
    while True:
        print(f"How long did it take for you to run 10km?, we are gonna wait for teh enter")
        run = input()
        if run == '':
            print(sum(average_runs)/len(average_runs))
            break
        else:
            average_runs.append(int(run))


                
#run_timing()

        
#Okay i solved the third one and it took much longer than it should, damn.
#Okay a before and after fucntion huh, lets do soemthing

number = float(1454.1213)

print(str(number).split('.')[0])

def before_after(before,after,number):
    int_part = str(number).split('.')[0][before:]
    float_part= str(number).split('.')[1][0:after]
    return float(f"{int_part}.{float_part}")

#print(before_after(2,3,1234.5678))

#Okay now its all about decimals huh
from decimal import *


def sum_decimals(num1,num2):
    sum = Decimal(num1)+Decimal(num2)
    return sum

print(sum_decimals('0.1','0.2'))



