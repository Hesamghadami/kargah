import random
from datetime import date,timedelta
boys=["ali","arian","mahan","mohhamad","amir","ho3ein","reza","omid","hassan","rasoul"]
girls=["zahra","fatemeh","kimia","helia","artmis","sogand","anahita","melisa","ayda","dorsa"]
start_date=date(2025,12,10)
for i in range(10):
    boys_chosen=random.choice(boys)
    girls_chosen=random.choice(girls)
    boys.remove(boys_chosen)
    girls.remove(girls_chosen)
    random_days=random.randint(0,60)
    date_of_date=start_date+timedelta(days=random_days)
    print(f"{boys_chosen}->{girls_chosen}->in date->{date_of_date}")