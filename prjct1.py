import csv
rn = ""
ccc = input("want to read or write? (r/w): ").strip().lower()
if ccc == "r":
    file_path = "data.csv"
    rn = int(input("enter the roll number to search: ").strip())
    with open(file_path, "r", newline="") as file:
        csv_reader = csv.reader(file)
        found = False
        for row in csv_reader:
            if len(row) > 3 and row[3] == str(rn):
                print("Record found:")
                print("name:", row[0])
                print("age:", row[1])
                print("address:", row[2])
                print("roll number:", row[3])
                print("science marks:", row[4])
                print("math marks:", row[5])
                print("english marks:", row[6])
                print("total marks:", row[7])
                print("percentage:", row[8])
                print("status:", row[9])
                found = True
                break
        if not found:
            print("Record not found.")
else:
    file_path = "data.csv"
    header = ["Name", "Age", "address", "Roll Number", "science", "math", "english", "total marks", "percentage", "status"]
    
    existing_rolls = set()
    try:
        with open(file_path, "r", newline="") as read_file:
            reader = csv.reader(read_file)
            next(reader, None)
            for row in reader:
                if len(row) > 3:
                    existing_rolls.add(row[3])
    except FileNotFoundError:
        pass
    header_exists = False
    try:
        with open(file_path, "r", newline="") as check_file:
            reader = csv.reader(check_file)
            first_row = next(reader, [])
            if first_row and all(col in first_row for col in header):
                header_exists = True
    except FileNotFoundError:
        header_exists = False

    with open(file_path, "a", newline="") as file:
        csv_writer = csv.writer(file)
        if not header_exists:
            csv_writer.writerow(header)

        while True:
            a = input("Enter name: ").strip()
            if a == "":
                print("Name cannot be empty. Please enter a valid name.")
                continue

            try:
                b = int(input("Enter age: "))
            except ValueError:
                print("Invalid age entered. Please enter a valid integer age.")
                continue

            if b < 0 or b > 100:
                print("Invalid age entered. Please enter age between 0 and 100.")
                continue

            c = input("Enter address: ").strip()
            if c == "":
                print("Address cannot be empty. Please enter a valid address.")
                continue

            d = input("Enter Roll Number: ").strip()
            if d == "":
                print("Roll number cannot be empty. Please enter a valid roll number.")
                continue
            if len(d) > 10:
                print("Roll number cannot be more than 10 characters. Please enter a valid roll number.")
                continue
            if d in existing_rolls:
                print("Roll number already exists.")
                continue
            try:
                e = int(input("Enter science marks: "))
                if e < 0 or e > 75:
                    print("Invalid science marks entered. Please enter marks between 0 and 75.")
                    continue
                f = int(input("Enter math marks: "))
                if f < 0 or f > 75:
                    print("Invalid math marks entered. Please enter marks between 0 and 75.")
                    continue
                g = int(input("Enter english marks: "))
                if g < 0 or g > 75:
                    print("Invalid english marks entered. Please enter marks between 0 and 75.")
                    continue
            except ValueError:
                print("Invalid marks entered. Please enter integer values for marks.")
                continue
            total = e + f + g
            percentage = (total / 225) * 100
            status = "pass" if percentage >= 32 else "fail"
            percentage = round(percentage, 2)

            csv_writer.writerow([a, b, c, d, e, f, g, total, percentage, status])
            existing_rolls.add(d)
            rn = d

            h = input("Do you want to continue? (y/n): ").strip().lower()
            if h != "y":
                break
ddd= input("do you want to print report card? (y/n): ").strip().lower()
if ddd == "y" or ddd == "Y":
    file_path = "data.csv"
    xyz =input("print report card for roll:" + str(rn) + " ? (y/n): ").strip().lower()
    if xyz == "y":
        with open(file_path, "r", newline="") as file:
            csv_reader = csv.reader(file)
            found = False
            for row in csv_reader:
                if len(row) > 3 and row[3] == str(rn):
                    print("Record found:")
                    print("printing report card for roll number:", row[3])
                    h = open("report_card" + row[3] + ".txt", "w")
                    h.write(f"""SCHOOL NAME
SCHOOL ADDRESS
__________________________________________________________________________________________
REPORT CARD
_________________________________________________________________________________________
Name: {row[0]}      Age: {row[1]}      Address: {row[2]}      Roll Number: {row[3]}
__________________________________________________________________________________________
Science Marks: {row[4]}
Math Marks: {row[5]}
English Marks: {row[6]}
__________________________________________________________________________________________
Total Marks: {row[7]}
__________________________________________________________________________________________
Percentage: {row[8]}%
__________________________________________________________________________________________
Status: {row[9]}
__________________________________________________________________________________________
Remarks: Congrats! Keep up the good work!""")
                found = True
                break
        if not found:
            print("Record not found.")
    elif xyz == "n" or xyz == "N":
            rn = int(input("enter the roll number to search: ").strip())
    file_path = "data.csv"
    with open(file_path, "r", newline="") as file:
        csv_reader = csv.reader(file)
        found = False
        for row in csv_reader:
            if len(row) > 3 and row[3] == str(rn):
                print("Record found:")
                h = open("report_card" + row[3] + ".txt", "w")
                h.write(f"""SCHOOL NAME
SCHOOL ADDRESS
__________________________________________________________________________________________
REPORT CARD
_________________________________________________________________________________________
Name: {row[0]}      Age: {row[1]}      Address: {row[2]}      Roll Number: {row[3]}
__________________________________________________________________________________________
Science Marks: {row[4]}
Math Marks: {row[5]}
English Marks: {row[6]}
__________________________________________________________________________________________
Total Marks: {row[7]}
__________________________________________________________________________________________
Percentage: {row[8]}%
__________________________________________________________________________________________
Status: {row[9]}
__________________________________________________________________________________________
Remarks: Congrats! Keep up the good work!""")
                found = True
                break
        if not found:
            print("Record not found.")