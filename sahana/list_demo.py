my_list=["apple","banana","orange"]
print(my_list)
numbers=[1,2,3,4,5]
print(numbers)
#Mixed data types
mixed = ["lakshimi",8,5.5,true]
print(mixed)
#empty list
Empty_list=[]
print(len(Empty_list))
#accessing elements from list - index
fruits ={"mango" ,"cherry" ,"grapes"}
print(fruits)
#access first item
first_item =fruits[0]
print(first_item)
#access third item
third_item =fruits[2]
print(third_item)
#access last item
last_item =fruits[3]
print(last_item)
#access last item using negative index
last_item_alt = fruits[-1]
print(last_item_alt)
#updating list item
foods = ["dosa" ,"chappathi" ,"idly" ,"pongal" ,"vada"]
foods[1] ="poori"
print(foods)
foods[2]="paneer butter masala"
print(foods)
foods[-1]="masala dosa"
print(foods)
#adding items to a list
#creat empty list
movies =[]
movies.append("dude")
movies.append("premalu")
movies.append("dragon")
#insert method
movies.insert(1,"dragon")
print(movies)
#extended method
movies.extended("visvaasam","amaran")
print(movies)