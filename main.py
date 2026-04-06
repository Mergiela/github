# Weather Severity Project

total_rain = 0.0
total_wind = 0.0
count = 0

while True:
    line = input().split()

    rain = float(line[0])

    if rain == -1.0:
        break

    wind = float(line[1])

    total_rain += rain
    total_wind += wind
    count += 1

average_rain = total_rain / count
average_wind = total_wind / count
severity = (average_rain * 10) + average_wind

print(f"The average rain is {average_rain:.1f} inches")
print(f"The average wind is {average_wind:.1f} mph")
print(f"The weather severity for these {count} readings is: {severity:.1f}")