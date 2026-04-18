def hotel_cost(night_cost):
    return 200*night_cost

def plane_ride_cost(city):
    if "Dehli " == city:
     return 2500
    elif "Mumbai" == city:
       return 2200
    elif "Chennai" == city:
       return 47500
    elif " Kolkata" == city:
       return 5000
def rental_car_cost(days):
       if days>=3 :
          return 1000*days - 20
       elif days>=3 :
          return 800*days - 20
       else:
          return 500*days
def trip_cost(city, days, spending_money):
   return rental_car_cost(days) + hotel_cost(days) + plane_ride_cost(city) + spending_money

print("Cost of car rental: ", rental_car_cost(5))
print("Cost of plane ride: ", plane_ride_cost(Dehli))
print("hotel cost: ", hotel_cost(5))
print("Total cost fo the trip: ", trip_cost("Dehli",5,5000))