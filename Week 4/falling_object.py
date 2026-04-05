import math
#v(t) = sqrt(mg/c) * (1 - exp((-sqrt(mgc)/m)t))

m = float(input("Mass: "))
g = float(input("acceleration due to gravity: "))
t = float(input("time: "))
p = float(input("density of fluid: "))
a = float(input("cross sectional area of projectile: "))
C = float(input("drag constant: "))
c = .5 * p * a * C
# exp = math.exp()

v= math.sqrt(m * g / c) * (1 - math.exp(( -math.sqrt(m * g * c) / m) * t))

print()
print(f"The inner value of c is : {c:.3f}")
print(f"the velocity after {t} seconds is: {v:.3f} m/s")
