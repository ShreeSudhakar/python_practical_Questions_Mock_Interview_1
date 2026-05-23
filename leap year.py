# Taking an input year from user
Year = int(input("Enter the year to check whether a leap year or not: "))
def leapyear(Year):
  #Condition to check if the given year is leap year or not
  if Year % 4 == 0:
    print("The given Year is a leap year")
  # Else it is not a leap year
  else:
    print ("The given Year is not a leap year")
# Printing the leap year result
leapyear(Year)
