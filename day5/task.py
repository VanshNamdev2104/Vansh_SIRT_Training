import numpy as np

print("--- Level 1: Basics ---")

# Q1. Create an array containing [10, 20, 30, 40, 50]
print("\nQ1:")
arr1 = np.array([10, 20, 30, 40, 50])
print("Array:", arr1)

# Q2. Access Elements
print("\nQ2:")
arr2 = np.array([5, 10, 15, 20, 25])
print("First element:", arr2[0])
print("Last element:", arr2[-1])
print("Third element:", arr2[2])

# Q3. Modify Elements
print("\nQ3:")
arr3 = np.array([1, 2, 3, 4, 5])
arr3[2] = 100
print("Modified array:", arr3)

# Q4. Array Length
print("\nQ4:")
arr4 = np.array([11, 22, 33, 44, 55])
print("Length of array:", len(arr4))


print("\n--- Level 2: Mathematical Operations ---")

# Q5. Add 10
print("\nQ5:")
arr5 = np.array([1, 2, 3, 4, 5])
result5 = arr5 + 10
print("Add 10 result:", result5)

# Q6. Multiply
print("\nQ6:")
arr6 = np.array([2, 4, 6, 8])
result6 = arr6 * 5
print("Multiply by 5 result:", result6)

# Q7. Square Numbers
print("\nQ7:")
arr7 = np.array([1, 2, 3, 4, 5])
result7 = arr7 ** 2
print("Squared array:", result7)


print("\n--- Level 3: Statistics ---")

# Q8. Find Sum
print("\nQ8:")
marks = np.array([80, 70, 90, 60, 85])
total_marks = np.sum(marks)
print("Total marks:", total_marks)

# Q9. Find Average
print("\nQ9:")
average_marks = np.mean(marks)
print("Average marks:", average_marks)

# Q10. Highest and Lowest
print("\nQ10:")
stats_arr = np.array([45, 90, 23, 67, 88])
print("Maximum:", np.max(stats_arr))
print("Minimum:", np.min(stats_arr))


print("\n--- Level 4: Array Creation ---")

# Q11. Zeros Array
print("\nQ11:")
zeros_arr = np.zeros(10)
print("Zeros array:", zeros_arr)

# Q12. Ones Array
print("\nQ12:")
ones_arr = np.ones(8)
print("Ones array:", ones_arr)

# Q13. Range
print("\nQ13:")
range_arr = np.arange(1, 11)
print("Range 1-10:", range_arr)

# Q14. Even Numbers
print("\nQ14:")
even_arr = np.arange(2, 21, 2)
print("Even numbers:", even_arr)


print("\n--- Level 5: 2D Arrays ---")

# Q15. Create Matrix
print("\nQ15:")
matrix = np.array([[1, 2], [3, 4]])
print("Matrix:\n", matrix)

# Q16. Access Element
print("\nQ16:")
arr16 = np.array([
    [10, 20, 30],
    [40, 50, 60]
])
print("Element 20:", arr16[0, 1])
print("Element 60:", arr16[1, 2])

# Q17. Shape
print("\nQ17:")
arr17 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print("Shape of matrix:", arr17.shape)


print("\n--- Level 6: Real-Life Student Marks ---")

# Q18. Find total, average, highest, lowest
print("\nQ18:")
marks18 = np.array([78, 85, 92, 67, 88])
print("Total marks:", np.sum(marks18))
print("Average marks:", np.mean(marks18))
print("Highest marks:", np.max(marks18))
print("Lowest marks:", np.min(marks18))

# Q19. Add 5 grace marks
print("\nQ19:")
grace_marks = marks18 + 5
print("Grace marks array:", grace_marks)

# Q20. Print only students who scored more than 80
print("\nQ20:")
above_80 = marks18[marks18 > 80]
print("Marks > 80:", above_80)


print("\n--- Mini Project: Student Result Analyzer ---")
marks_project = np.array([78, 85, 92, 67, 88, 95, 72])
print("Total Marks:", np.sum(marks_project))
print("Average:", np.mean(marks_project))
print("Highest:", np.max(marks_project))
print("Lowest:", np.min(marks_project))
print("Students above 80:", marks_project[marks_project > 80])


print("\n--- Bonus Challenge ---")
# Convert [10, 20, 30, 40, 50] into [20, 40, 60, 80, 100] without loops, then find the average.
bonus_arr = np.array([10, 20, 30, 40, 50])
doubled_arr = bonus_arr * 2
bonus_average = np.mean(doubled_arr)
print("Converted Array:", doubled_arr)
print("Average of New Array:", bonus_average)
