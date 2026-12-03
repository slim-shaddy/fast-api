def calculate_homework(hwaargs):
    sumofgrades=0
    for homework in hwaargs.values():
        sumofgrades += homework
    finalgrade = sumofgrades/len(hwaargs)
    print(round(finalgrade))