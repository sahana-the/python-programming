p=int(input("enter a principle:"))
n=int(input("enter a number of years:"))
r=float(input("enter a rate of interest:"))
SI=p*n*r/100
print(SI)
total=SI+p
print(total)
monthly=SI/12*n
print(monthly)
