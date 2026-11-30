#print('Hello' != 'Hello')
#print(44==49)

#print((4<5) and (5<6))
#print((4<5) and (9<6))
#print((1==2) or (2==2))

#username = 'Mary'
#password = 'secret'
#if username == 'Mary':
    #print('Hello, Mary!')
   #if password == 'swordfish':
       # print('Access granted.')
   # else:
   #     print('Access denied.')

#name = 'Bob'
#age = 1999
#if name == 'Alice':
#    print('Hi, Alice.')
#elif age < 12:
#    print('You are not Alice, kiddo.')
#elif age > 2000:
#    print('Unlike you, Alice is not an undead, immortal vampire.')
#elif age > 100:
#    print('You are not Alice, grannie.')

print('Enter TB or GB for the advertised unit:')
unit = input('>')

#Calculate the amount that the advertised capacit
if unit == 'TB' or unit == 'tb':
    discrepancy = 1000000000000 / 1099511627776
elif unit == 'GB' or unit == 'gb':
    discrepancy = 1000000000 / 1073741824

print('Enter the adversitsed capacity')
advertised_capacity = input('>')
advertised_capacity = float(advertised_capacity)

#Calculate the real capacity, round it to the nearest hundredths,
# and convert it to a string so it can be concatenated:
real_capacity = str(round(advertised_capacity * discrepancy, 2))

print('The actual capacity is ' + real_capacity + ' ' + unit)