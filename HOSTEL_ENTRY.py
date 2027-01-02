class hostel_entry:
    
    def make_file():
        hostel_entry.file_name=str(input("ENTER FILE NAME: "))
        open(hostel_entry.file_name,"x")
        print(("*"*30),"YOUR FILE IS CREATED.",("*"*30),sep="\n")
    
    def entry():
        hostel_entry.rollno = input("ENTER ROLL NUMBER: ")
        hostel_entry.name = input("ENTER NAME: ").upper()
        hostel_entry.time = input("ENTER TIME (HOUR:MIN): ")

        try:
            hour_text, minute_text = hostel_entry.time.split(":")
            hour, minute = int(hour_text), int(minute_text)
            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                raise ValueError
        except ValueError:
            print("ENTER A VALID TIME IN 24-HOUR FORMAT (HH:MM).")
            return

        hostel_entry.late_entry_report = input("MAKE LATE FILE NAME: ")
        hostel_entry.data = "  ".join(
            (hostel_entry.rollno, hostel_entry.name, hostel_entry.time))

        with open(hostel_entry.file_name, "a") as entry_file:
            entry_file.write(hostel_entry.data + "\n")

        with open(hostel_entry.late_entry_report, "w") as report_file:
            if (hour, minute) > (22, 0):
                report_data = "\n".join(("=" * 30,"HOSTEL CURFEW AUDIT REPORT","=" * 30,"STUDENT NAME","ROLL NUMBER","LATE ENTRIES","-" * 30,hostel_entry.name,hostel_entry.rollno,hostel_entry.time,"1","=" * 30,))
                report_file.write(report_data)
                
    def update():
        with open(hostel_entry.file_name,"a") as f:
            hostel_entry.rollno = input("ENTER ROLL NUMBER: ")
            hostel_entry.name = input("ENTER NAME: ").upper()
            hostel_entry.time = input("ENTER TIME(HOUR:MIN): ")
            hostel_entry.up= "\n  ".join(map(str, (hostel_entry.rollno, hostel_entry.name, hostel_entry.time)))
            f.write(hostel_entry.up)

    
    def display_entry():
        with open(hostel_entry.file_name, "r") as f:
            print(f.read())

    def display_late_entry_report():
        with open(hostel_entry.late_entry_report, "r") as f:
            print(f.read())

print(("*"*30),"HOSTEL ENTRY RECORDS",("*"*30),"1. MAKE ENTRY FILE","2. PROVIDE ENTRY","3. UPDATE RECORDS","4. display_entry","5. display_late_entry_report",("*"*30),sep="\n")

while True:

    choice=int(input("ENTER YOUR CHOICE: "))

    if choice==1:
        hostel_entry.make_file()

    elif choice==2:
        hostel_entry.entry()

    elif choice==3:
        hostel_entry.update()

    
    elif choice==4:
        hostel_entry.display_entry()

    elif choice==5:
        hostel_entry.display_late_entry_report()

    else:
        print("INVALID!!!")