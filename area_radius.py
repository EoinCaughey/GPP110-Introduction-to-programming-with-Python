import math

pi = math.pi

area = int(input('Area of circle:'))
radius = float(math.sqrt(area / pi))

print('The radius of your circle is',"%.2f" % radius)
