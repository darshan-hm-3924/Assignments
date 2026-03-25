# program 1: Write a program to find common values from two list

list1=[2,3,4,5,7]
list2=[4,6,1,3,9]
common=[]
for val in list1:
    if val in list2:
        common.append(val)
print(common)

# program 2: Write a program to remove duplicate elements from the given list with the original order.
li=[2,3,8,4,2,5,9,3,6,7]
unique=[]
for i in li:
    if i not in unique:
        unique.append(i)
print(unique)


# program 3: Write a program to sort the list, dictionary. 
l=[7,4,6,2,3,5]
acc_ord=sorted(l)

dec_ord=sorted(l,reverse=True)
print(dec_ord)

# without using inbuilt method
a=[9,2,1,4,5,6,7,8,9]
for i in range(len(a)):
    for j in range(len(a)-i-1):
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]
print(a)

# dictinary
mydict = { "banana": 2, "cherry": 9,"apple": 5}
sorted_by_keys = dict(sorted(mydict.items()))
print("Sorted by keys:", sorted_by_keys)

# without using inbuilt method
mydict = { "cherry": 9,"apple": 5, "banana": 2}
keys = list(mydict.keys())
for i in range(len(keys)):
    for j in range(0, len(keys)-i-1):
        if keys[j] > keys[j+1]:
            keys[j], keys[j+1] = keys[j+1], keys[j]
sorted_dict = {}
for k in keys:
    sorted_dict[k] = mydict[k]
print("Dictionary sorted by keys:", sorted_dict)

#program 4 : Write a program to convert decimal number into octal and vice versa.
decimal=25
octal=""
num=decimal

while num>0:
    remainder=num % 8
    octal=str(remainder)+octal
    num=num//8

print(f"Decimal {decimal} => Octal {octal}")
octal=31
decimal=0
place=0
num=octal
while num > 0:
    digit=num % 10          
    decimal+=digit*(8**place)  
    num=num//10           
    place+=1                
print(f"Octal {octal} ==> Decimal {decimal}")

# program 5:Write a program to print all prime numbers between 0, 10 using list comprehension.
prime_num = [x for x in range(2, 11) if all(x % i != 0 for i in range(2, x))]
print(prime_num)

# program 6:Write a method to take a list as an input and gives the output as a list of tuples. where each tuple will contain (index, value).
def fuc(li):
    res=[]
    for i in range(len(li)):
        res.append((i,li[i]))
    return res
l=["one","two","three"]
ans=fuc(l)
print(ans)

# program 7:Program to accept a matrix of order MxM and interchange the diagonals.
n=int(input("enter the size of matrix"))
m=[]
print("Enter matrix elements:")
for i in range(n):
    row=[]
    for j in range(n):
        val=int(input())
        row.append(val)
    m.append(row)
print("oringinal matrix",m)
for i in range(n):
    m[i][i], m[i][n-i-1] = m[i][n-i-1], m[i][i]
print("after interchange",m)

# program 8:Program to accept a text file as input and print the text in a new file with the first alphabet of each word capitalized. Also, print the number of white spaces in the new file. 

with open("example.txt",'r')as f:
    text=f.read()
capitalize=text.split()
res=" "
whitespace=0
for word in capitalize:
    cap=word.capitalize()
    res+=cap+" "
    whitespace+=1
print(res)
with open ("newfile.txt",'w')as file:
    file.write(res.strip())

print("whitespace :",whitespace-1)

