# list = ["apple", "banana", "mango", 
#  "orange", "grapes"]
# print(list[0:3])
# list.append("Pineapple")
# print(list)
# list.remove("banana")
# print(list)
# print(list)


#task2
# tuple=(
#     ("name", "vansh"),
#     ("Age", 21),
#     ("City", "surat"),
#     ("course" , "B tech")
# )
# for j,k in tuple:
#     print(j, ":", k)


#task3
# set = {"Rahul", "Priya", "Rahul",
#  "Rohan", "Priya", "Sneha"}
# print(set.add("Amit"))
# print(set)
# print(set.remove("Rahul"))

#task4
dict = {
    "rahul": 85,
    "Priya": 90,
    "Rohan": 65
}

for j , k in dict.items():
    if dict[j] >= 80:
        print(f"{j} is passed with {k} marks")
    else:
         print(f"{j} is failed with {k} marks")
    



 