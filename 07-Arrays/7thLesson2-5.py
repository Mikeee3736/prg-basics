# The data below represents a cinema's seating arrangement. Write a program that:

# calculates how many seats are available
# calculates how many seats are booked
# informs what the status of a seat is in a given row and given place (available or booked)
# 5x5 cinema seating
# A = Available, B = Booked
cinema_seats = [
   ['A', 'A', 'B', 'A', 'A'],
   ['A', 'B', 'B', 'A', 'A'],
   ['A', 'A', 'A', 'A', 'B'],
   ['B', 'A', 'A', 'A', 'A'],
   ['A', 'B', 'A', 'A', 'A']
]

total_seats=0
for row in cinema_seats:
    for seats in row:
        total_seats= total_seats+ 1
print('CINEMA INFORMATION TABLE')
print('Total seats:', total_seats)
print('Seats available:',...)
print('Seats booked:', ...)
print('Seat in row 1, place 1:', ...)
print('Seat in row 5, place 5:', ...)
print('Seat in row 3, place 5:', ...)
