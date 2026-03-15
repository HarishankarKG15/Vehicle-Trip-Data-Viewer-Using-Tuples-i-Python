a = input("Enter vehicle number: ")
b = float(input("Enter distance: "))
c = float(input("Enter time: "))

trip = (a, b, c)   

print("Vehicle no:", trip[0])
print("Distance:", trip[1],"km")
print("Time:", trip[2],"hours")