import sys
name = sys.argv[1]
working_days = float(sys.argv[2])
attended_days = float(sys.argv[3])

percentage = number of days attended /total working days * 100

if percentage >=75:
  status = "Eligible"
else:
  status = "Not Eligible"

print("Employee name:",name)
print("Working days:",days)
print("attended days:",attended)
print("total percentage:",total)
print("Return status:",status)
print("pull:")
