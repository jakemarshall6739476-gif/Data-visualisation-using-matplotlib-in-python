import matplotlib.pyplot as plt 
import numpy as np
#scatterplot
days = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
price = [2800, 2900, 30340, 34000, 34465, 36000, 45567]

plt.scatter(days, price)
plt.title("sales last week")
plt.xlabel("day")
plt.ylabel("revenue")
plt.show()

#line graph
x = [1,2,3,4,5,6,7,8]
y = [10,30,20,55,60,90,20, 80]

plt.plot(x, y, color= "green", linewidth= 3, marker= "o", linestyle= "--")

plt.title("sales")
plt.xlabel("quarter")
plt.ylabel("peak")
plt.show()

deaths = [10,100,200,300,400,500]
blast_radius = [1000,1500,2000,2500,3000,3100]

plt.bar(deaths, blast_radius, color= "red", edgecolor= "black", linewidth= 2)
plt.title("hiroshima")
plt.xlabel("deaths")
plt.ylabel("blastR (km)")
plt.show()

brands = ["Lockheed", "general electric", "BAE systems", "northropGrumman", "Dassault"]
revenue = 100000000, 200000000, 23569483, 30000000, 17893673
explode = 0.1, 0.5, 0,0,0
colours = "red", "blue", "green", "orange", "yellow"
print(sum(revenue))
plt.pie(revenue, labels= brands, explode= explode, autopct= "%1.2f%%", colors= colours, shadow=True )
plt.title("Aerospace rev")
plt.show()

data = [ [10,40,50,80,90],
        [20,40,60,20,80],
        [10,30,60,20,90]
]
plt.boxplot(data)
plt.title("opening/closing")
plt.xlabel("groups")
plt.ylabel("O/C prices")
plt.show()

np.random.seed(10)
data = np.random.rand(10, 10)

plt.imshow(data, cmap= "viridis", interpolation= "nearest")
plt.title("heatmap")
plt.xlabel("x-axis")
plt.ylabel("values")
plt.show()

prices = [1000, 2000,3000,4000,6000,100,200,400,6000,800]
plt.hist(x, bins=5, color= "red", linestyle="--", edgecolor="black", alpha= 0.5)
plt.title("price fluctuation")
plt.xlabel("months")
plt.ylabel("prices")
plt.show()

#line graph using figure class
fig = plt.figure(figsize=(6,4), facecolor= "blue")
ax = fig.add_axes([0.1, 0.1, 0.6, 0.6])
x1 = [1,2,3,4]
y1 = [10,30,20,50]
ax.plot(x1,y1)

plt.title("line plotting")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.show()

from matplotlib.figure import Figure
#axes class (subplots)
x2 = [10,20,30,40]
y2= [10,15,25,35]
fig = plt.figure(figsize=(5,4))
ax = fig.add_axes([0.1, 0.1, 0.6, 0.6])

ax.plot(x2, y2)
ax.plot(y2,x2)

ax.set_title("linear graph")
ax.set_xlabel("x-axis")
ax.set_ylabel("y-axis") 
ax.legend(labels= ("line 1", "line 2"))
plt.show()

x3 = [10,20,30,40]
y3 = [10,15,25,35]

fig = plt.figure(figsize=(10,5))
ax1 = fig.add_axes([0.1,0.1,0.25,0.6])
ax2 = fig.add_axes([0.65, 0.1, 0.25, 0.6])

ax1.plot(x3,y3)
ax2.plot(y3,x3)
plt.show()


x4 = [10,20,30,40]
y4 = [10,15,25,35]
plt.figure()
plt.subplot(121)
plt.plot(x4,y4)

plt.subplot(122)
plt.plot(y4,x4)
plt.show()
