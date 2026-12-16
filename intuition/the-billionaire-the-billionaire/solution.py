def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    n = len(salaries)
    arr = sorted(salaries)
    if n % 2 != 0:
        i = int(n/2)
        return arr[i]
    else:
        i1 = int(n/2) - 1
        i2 = int(n/2)
        return (arr[i1] + arr[i2])/2
