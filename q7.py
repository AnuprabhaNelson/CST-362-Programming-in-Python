#Convert the seconds to hours : minute : seconds
seconds = int(input("enter no: "))

hours = seconds // 3600
minutes = (seconds % 3600) // 60
secs = seconds % 60

print(hours, ":", minutes, ":", secs)
