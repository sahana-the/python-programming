import matplotlib.pyplot as plt
days =["Mon","Tue","Wed","Thur","Fri","Sat","Sun"]
visits =[250, 270, 300,  200, 350, 400, 420]
plt.plot(days,visits)
plt.title("Website Traffic Over a week")
plt.xlabel("Days of the week")
plt.ylabel("Number of visits")
plt.show()
