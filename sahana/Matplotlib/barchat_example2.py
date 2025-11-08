import matplotlib.pyplot as plt
departments =["IT", "Finance" , "HR"]
salaries =[60000,70000,50000]
plt.bar(departments,salaries,color = ["blue","green","orange"],width=0.5)
plt.title("Average salary by departments")
plt.xlabel("departments")
plt.ylabel("Average salary")
plt.show()