#35.74 + 0.6215T - 35.75(V^0.16) + 0.4275T(V^0.16)

def calculate_wind_chill(temp, speed):
    wind_chill = 35.74 + 0.6215 * temp - 35.75 * (speed ** 0.16) + 0.4275 * temp * (speed ** 0.16)
    return wind_chill

def convert_c_to_f(temp):
    temp = temp * (9 / 5) + 32
    return temp

temp = float(input("What is the temperature? "))
type = input("Fahrenheit or Celsius (F/C)? ").lower()

if type == "c":
    #temp = temp * (9 / 5) + 32
    temp = convert_c_to_f(temp)


speed = 0
while speed < 60:
    speed = speed + 5
    print(f"At temperature {temp:.1f}F, and wind speed {speed} mph, the wind chill is : {calculate_wind_chill(temp, speed):.2f}F")


