# we have 100 rupees notes 50 rupess notes and 10 rupees notes

# 5660

# how many 100 rupess note you will withdraw
# how many 50 rupess 
# how many 10 rupess

# 100 - 56
# 50 - 1
# 10 - 1


# print(10%3)

# modulo is arithematic operators


# Taking total amount as input from user
Amount =int(input("Please Enter Amount for Withdraw :"))

# Calculating the number of notes of different denominations
note_1 = Amount//100
note_2 = (Amount%100)//50
note_3 = ((Amount%100)%50)//10


print( "notes of 100 rupee" , note_1)
print("notes of 50 rupee" , note_2)
print("notes of 10 rupee" , note_3)
