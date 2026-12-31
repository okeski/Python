wizard_list = ['spider legs', 'toe of frog', 'eye of newt',   'bat wing', 'slug butter', 'snake dandruff']
print(wizard_list)
print(wizard_list[2])

wizard_list[2] = 'snail tongue'
print(wizard_list)

print(wizard_list[2:5])

wizard_list.append('swamp grass')
wizard_list.append('hemlock')
wizard_list.append('mandrake')
print(wizard_list)

del wizard_list[5]
print(wizard_list)


list1 = [1, 2, 3, 4]
list2 = ['I', 'tripped', 'over', 'and', 'hit', 'my', 'foot']
print(list1 + list2)

list3 = list1 + list2
print(list3)

list4 = [1, 2]
print(list4 * 5)
