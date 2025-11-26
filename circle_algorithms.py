import matplotlib.pyplot as plt

"""
 Parameters:
        xc (int): X-coordinate of the circle center  
        yc (int): Y-coordinate of the circle center  
        r (int): Circle radius  

    Returns:
        List of (x, y) points forming the circle
"""

#Bresenhams
def draw_circle_bresenham(xc, yc, r):
   x = 0
   y = r
   d = 3 - (2 * r)  #initial d (d0)
   points = []

   def plot_circle_points(xc, yc, x, y):
       # 8 symmetric points
       points.extend ( [ (xc + x, yc + y), (xc - x, yc + y),
                         (xc + x, yc - y), (xc - x, yc - y),
                         (xc + y, yc + x), (xc - y, yc + x),
                         (xc + y, yc - x), (xc - y, yc - x) ] )
   plot_circle_points(xc, yc, x, y)
   
   while x <= y:
       if d < 0:
           d += 4 * x + 6
           print("d = ",d)
       else:
           d += 4 * (x - y) + 10
           y -= 1
           print("d = ",d)
       x += 1
       plot_circle_points(xc, yc, x, y)
   return points

#MidPoint
def draw_circle_midpoint(xc, yc, r):
   x = 0
   y = r
   d = 1 - r # initial d
   points = []

   def plot_circle_points(xc, yc, x, y):
       # 8 symmetric points
       points.extend ( [ (xc + x, yc + y), (xc - x, yc + y),
                         (xc + x, yc - y), (xc - x, yc - y),
                         (xc + y, yc + x), (xc - y, yc + x),
                         (xc + y, yc - x), (xc - y, yc - x) ] )
       
   plot_circle_points(xc, yc, x, y)
   while x <= y:
       if d < 0:
           d += 2 * x + 3
           print("d = ",d)  
       else:
           d += 2 * (x - y) + 5
           y -= 1
           print("d = ",d)
       x += 1
       plot_circle_points(xc, yc, x, y)
   return points


choice = input(" 1- Bresenahms       2- Midpoint      ")

if(choice == "1"):
    circle_points = draw_circle_bresenham(0, 0, 5)
    for i in range(0, len(circle_points), 8):
     print(circle_points[i:i+8])

elif (choice == "2"):
    circle_points = draw_circle_midpoint(0, 0, 5)
    for i in range(0, len(circle_points), 8):
     print(circle_points[i:i+8])

else:
    print("Please pick 1 or 2:      ")
    exit()  ### make it a loop 
    

# drawing the circle visually
# Extract for plot
xs = [p[0] for p in circle_points]
ys = [p[1] for p in circle_points]

plt.scatter(xs, ys, s=12)
plt.gca().set_aspect('equal', adjustable='box')
plt.grid(True)
plt.title("Circle Plot")
plt.xlabel("X")
plt.ylabel("Y")


plt.show()

