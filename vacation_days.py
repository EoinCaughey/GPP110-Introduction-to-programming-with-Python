
vacation_days = int(input('Enter the number of vacation days: '))

week = vacation_days // 7
day = vacation_days % 7


if week == 0:
    pass
elif week == 1:
    print(week, 'week')
elif week > 1:
    print(week, 'weeks')


if day == 0:
    pass
elif day == 1:
    print(day, 'day')
elif day > 1:
    print(day, 'days')
