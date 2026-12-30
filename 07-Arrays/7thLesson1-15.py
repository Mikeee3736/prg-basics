car_fuel_consumption = [7.2, 6.8, 7.5, 7.0, 7.1, 6.9, 7.3]
bank_transactions = [-150, -20, 300, -45, -60, 500, -120]
def f(arr):
    i=0
    for i in range(len(arr)):
        for j in range(len(arr)-1):
            if arr[j]>arr[j+1]:
                z=arr[j+1]
                arr[j+1]=arr[j]
                arr[j]=z
        i=i+1
    return arr

print("Car fuel consumption:",f(car_fuel_consumption))
print("Bank transactions:", f(bank_transactions))