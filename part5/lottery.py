from datetime import date 

class LotteryDraw:
    def __init__(self,round_week:int,round_date:date,numbers:list):
        self.round_week=round_week
        self.round_date=round_date
        self.numbers=numbers
round1=LotteryDraw(1,date(2025,12,4),[1,4,8,12,13,14,33])

print(round1.round_week)
print(round1.round_date)

for number in round1.numbers:
    print(number)