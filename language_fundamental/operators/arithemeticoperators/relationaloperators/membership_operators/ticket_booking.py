
avail_seats = 14

age = int(input("enter age"))

if age>=18:

    seat_count = int(input("enter no of seat"))

    if avail_seats<=seat_count:

        print("tickets booked")

    else:

        print("not available")

else:

    print("invalid age")