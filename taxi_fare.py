BASE_FARE = 50
FARE_PER_KM = 10

def calculate_fare(distance):
    return BASE_FARE + distance * FARE_PER_KM

trips = [5, 10, 3]
total_fare = 0
for i, distance in enumerate(trips, 1):
    fare = calculate_fare(distance)
    total_fare += fare
    print("Trip", i, ":", "$" + str(fare))
print("Total Fare:", "$" + str(total_fare))
