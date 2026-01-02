#سلام
input_string = input()
people = eval(input_string)
name=""
min=100000000000
for k,v in people.items():
    if v < min :
        min=v
        name=k
print(name, min)

namee=""
max=0
for k,v in people.items():
    if v > max :
        max=v
        namee=k
print(namee, max)


l=[]
for k,v in people.items():
    if v == 20 :
        l.append(k)
print(l)

if "sara" in people:
    print("YES")
else :
    print("NO")

people["Maryam"]=34

print(people)
