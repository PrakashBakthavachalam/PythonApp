Cities1= ["Stuttgart","Munich","Frankfurt" ,"Munich","Hyderabad","Chennai" ]
Cities2= ["Stuttgart","Munich","Frankfurt" ,"Munich" ,"Bangalore","Coimbatore"]
Cities3= {"Stuttgart","Munich","Frankfurt" ,"Munich" ,"Bangalore"}
Cities4= {"Stuttgart","Munich","Frankfurt" ,"Munich" ,"Bangalore","Coimbatore"}

city1 = set(Cities1)
city2 = set(Cities2)

#print(Cities1.union(Cities2)) Union attribute not allowed for list
print(Cities3.union(Cities4)) # Uniion is allowed for Set 
print(city1.union(city2))


print(city1.intersection(city2))
print(Cities3.intersection(Cities4))
print(Cities3.difference(Cities4)) # Uniion is allowed for Set 
print(Cities4.difference(Cities3)) # Uniion is allowed for Set 
Cities4.remove("Coimbatore")
print(Cities4.difference(Cities3)) # Uniion is allowed for Set 