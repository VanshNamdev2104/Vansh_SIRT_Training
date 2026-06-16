arr = [23,45,65,34,67,33]

target = 67
for i in range(len(arr)):
    if arr[i] == target:
        print(f"Element Found at {i}")
        break
else:
    print("Element not found")    
    