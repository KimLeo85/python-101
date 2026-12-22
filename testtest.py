

a=5
b=24
week_day=["SUN","MON","TUE","WED","THU","FRI","SAT"]
months=["January", "February", "March",
    "April", "May", "June",
    "July", "August", "September",
    "October", "November", "December"
]

thriday_one=["January", "March", "May", "July", "August", "October", "December"]
thrday=["April", "June", "September", "November"]
# Feb 2016 is 29 days because it is leap year


A={
    "January":"31", "February":"29", "March":"31",
    "April":"30", "May":"31", "June":"30",
    "July":"31", "August":"31", "September":"30",
    "October":"31", "November":"30", "December":"31"
   }
month=A[a][0]
for i in range(len(months)):
    if i==A[0][i]:

Day=week_day[]
