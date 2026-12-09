#### python datatypes

age = 25 
name = 'shreyas'
is_student =True

print(type(age))

rollno = input("Enter your roll number: ")

print(rollno)

### list, tuple , dictionary


# list
cars =['bmw','mercedes','volkswagon',25]

print(cars[2])

cars.append('lamborgini')

print(cars)


#tuple

cars =('bmw','mercedes','volkswagon',25)

#print(cars(3)) #not callable

# there cannnot be made changes in tuple or not callable it is fixed

#dictionary

cars = {
    'brand':'toyota',
    'model':'fortuner',
    'model_no':'6974'


}
print(cars)

print(cars.get('model'))

cars['launch_year']=90

print(cars)









