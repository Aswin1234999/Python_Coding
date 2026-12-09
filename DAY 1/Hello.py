n=int(input("Enter the balance amount:"))
c_100=n//100
n=n%100

c_50=n//50
n=n%50

c_20=n//20
n=n%20

c_10=n//10
n=n%10

c_5=n//5
n=n%5

c_2=n//2
n=n%2

c_1=n

total_notes=c_100+c_50+c_20+c_10+c_5+c_2+c_1
print(total_notes)
