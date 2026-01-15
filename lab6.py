


#Ricardo Cruz
#Lab 5


x = 0          
secret = 8  


while x != secret:
    x = float(input("Guess a number between 1 and 20: "))

    if x < secret:
        print("go higher")
    
    elif x > secret:
        print("go lower")
    
    else:
        print("Correct and Happy Holidays!")






