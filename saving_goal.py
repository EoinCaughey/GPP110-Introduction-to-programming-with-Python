
investmentSEK = int(input('Enter value of initial investment in SEK: '))
goalSEK = int(input('Enter goal return on investment in SEK: '))
interestRate = float(input('Enter current expected interest rate: '))

# Initialises year counter at zero; 
year = 0

while investmentSEK < goalSEK:

    investmentSEK += (investmentSEK * (interestRate / 100) )
    year += 1

if investmentSEK >= goalSEK:
    print('Goal ROI reached on end of year', year)