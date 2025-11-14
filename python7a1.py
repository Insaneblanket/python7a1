list = ["MAngo", "Orange", "Banana", "Apple", "Guava"]

print("Length of this list is: ", len(list))
print("Fist word of this list is: ", list[0])
print("Last value of this list is: ", list[-2])

list.append('Coconut')
print("updated list ", list)

list.remove('Apple')
print("Updated list" , list)

list.sort()
print("Updated list" , list)

list.pop(2)
print("Updated list" , list)

list.reverse()
print("Updated list" , list)

print("Multiplication of the list: ", list*2)

sliced = list[2:4]
print("Sliced list" , sliced)

sliced.clear()
print("Updated list" , sliced)