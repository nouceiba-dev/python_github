# WE make this code for an application :

#1-(if / else):
#we use it if we have one condition.

print("Welcome to my application")

age = int(input("How old are you ?\n"))

if age >= 12 :
    print("Good, you can use this app ." )
else :
    print("Sorry, you cant use this app !") 

  
   # This part of the code : name "code block "
# if age >= 12 :
        #print("Good, you can use this app ." )
# else :
    #print("Sorry, you cant use this app !") 
    

#-------------------------------------------------
#2-(if / elif /else):
#we use it if we have more than one condition.
 
number = float(input("Enter a number :\n"))
if number > 0 :
    print("The number is positive")
elif number < 0 :
    print("The number is negative")
else :
    print("The number is zero")  

'''
 Exercise:
 Determine student grades (A, B, C, F) using
 conditional logic based on the input score:
 '''  

score = float(input("Enter your test score :\n")) 

if score >= 90 :
    print( "You got an A grade!")

elif score >= 75 :
    print("You got a B grade!") 

elif score >= 50 :
     print("You got a C grade!") 

else :
     print("You got an F grade!")
