import matplotlib.pyplot as plt
categories = ["math", "science", "history","english","tamil"]
scores =[98,87,90,70,93]
plt.bar(categories,scores,color = "blue")
plt.xlabel("categories")
plt.ylabel("scores")
plt.title("Exams scores by subjects")
plt.grid()
plt.show()