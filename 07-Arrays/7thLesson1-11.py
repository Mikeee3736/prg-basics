# The weather station measures temperature once a day. The measurement results for each day in March are stored in an array. Write a program that analyzes the temperature based on the observations from March and prints the following report:

# TEMPERATURE REPORT
# Month: March
# Number of measurements:
# Average temperature in the month:
# Minimum temperature:
# Maximum temperature:
# Number of days with negative temperature:
# ###
# # The weather station report
# #
temperatures = [
 3, 7, 1, -2, 6, -4, 5, 1, 2, 3,
 4, -1, 0, 2, -1, -2, 5, -2, 7, 2,
 -1, 4, 1, -4, 2, 3, 6, 7, 5, 7
]
print("TEMPERATURE REPORT")
print("MONTH: March")
print(f"Number of measurements: {len(temperatures)}")
print(f"Average temperature in the month: {sum(temperatures)/len(temperatures)}")
print(f"Minimum temperature: {min(temperatures)}")
print(f"Maximum temperature: {max(temperatures)}")
i=0
count_negative=0
while i<len(temperatures):
    if temperatures[i]<0:
        count_negative= count_negative+1
    i= i+1
print("Number of days with negative temperature:", count_negative )