import matplotlib. pyplot as plt
x_values = [1,2,3,4,5]
y_values = [2,4,6,8,10]
plt.plot( x_values, y_values)
plt.xlabel("x Axis Values")
plt.ylabel("y Axis Values")
plt.title("my first matplotlib plot")
plt.plot(x_values, y_values,color = "blue",marker = "o")
plt.grid()
plt.show()