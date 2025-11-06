#empty list
names = []

#use a for loop
for x in range(3):
    name = input('input a name: ')
    names.extend([name, name])

#this would output data elements
print(names)


for name in names:
    print(name)
