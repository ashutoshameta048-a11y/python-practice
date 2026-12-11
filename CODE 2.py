# Q1

'''class hostel_entry:
    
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
        print("INVALID!!!")'''


#Q2

class report:

    def file():
        report.marks_raw=input("ENTER YOUR FILE NAME: ")
        open (report.marks_raw,"x")
        print("FILE CREATED SUCCESSFULLY!!!")

    def entry():
        report.rollno=input("ENTER ROLL NO. : ")
        report.name=input("ENTER YOUR NAME: ")
        report.quiz1=str(input("ENTER QUIZ1 NUMBER: "))
        report.quiz2=str(input("ENTER QUIZ2 NUMBER: "))
        report.endsem=str(input("ENTER ENDSEM NUMBER: "))
        with open (report.marks_raw,"w") as f:
            report.data=str(report.rollno)+","+str(report.name)+","+str(report.quiz1)+","+str(report.quiz2)+","+str(report.endsem)
            f.write(report.data)
            print("DATA ENTERED SUCCESSFULLY!!!")

    def update():
        with open (report.marks_raw,"a") as f:
            report.rollno=input("ENTER ROLL NO. : ")
            report.name=input("ENTER YOUR NAME: ")
            report.quiz1=str(input("ENTER QUIZ1 NUMBER: "))
            report.quiz2=str(input("ENTER QUIZ2 NUMBER: "))
            report.endsem=str(input("ENTER ENDSEM NUMBER: "))
            report.data="\n".join(str(report.rollno)+","+str(report.name)+","+str(report.quiz1)+","+str(report.quiz2)+","+str(report.endsem))
            f.write(report.data)
            print("DATA ENTERED SUCCESSFULLY!!!")

        report.average=int(report.quiz1+report.quiz2+report.endsem)/3
                #report.report=input("ENTER YOUR FILE NAME: ")
        open (report.marks_raw_report,"x")
        with open (report.marks_raw_report,"w") as f:
                    report.data1="\n".join(("="*30,"STUDENT MARKSHEET & GRADE REPORT","="*30,"ROLL NO."+"     "+"NAME"+"     "+"AVG."+"     "+"GRADE","-"*30,str(report.rollno)+"     "+str(report.name)+"     "+str(report.average)))
                    f.write(report.data1)
        

    '''def final_report():
        
        report.average=int(report.quiz1+report.quiz2+report.endsem)/3
        #report.report=input("ENTER YOUR FILE NAME: ")
        open (report.marks_raw+"_report","x")
        with open (report.marks_raw+"_report","w") as f:
                report.data1="\n".join(("="*30,"STUDENT MARKSHEET & GRADE REPORT","="*30,"ROLL NO."+"     "+"NAME"+"     "+"AVG."+"     "+"GRADE","-"*30,str(report.rollno)+"     "+str(report.name)+"     "+str(report.average)))
                f.write(report.data1)'''

print("1. make file.","2. make entry.","3. update entry","4. final report",sep="\n")

while True:
    choice=int(input("ENTER YOUR CHOICE: "))

    if choice==1:
        report.file()

    elif choice==2:
        
        report.entry()

    elif choice==3:
        report.update()

    elif choice==4:
        report.final_report()

    else:
        print("INVALID")

# Question 2: Hotel Room Reservation System

'''class Hotel_Room:
    total_room_booked=0
    not_booked=list(range(1,101))
    booked=[]
    def __init__(self,room_no,type,price,is_booked=False):
        self.room_no=room_no
        self.type=type
        self.price=price
        self.is_booked=is_booked

    def book_room(self):
        if self.room_no in self.not_booked:
            self.is_booked=True
            Hotel_Room.total_room_booked+=1
            Hotel_Room.not_booked.remove(self.room_no)
            Hotel_Room.booked.append(self.room_no)
            self.nights=int(input("ENTER NUMBER OF NIGHTS YOU WILL STAY: "))
            if self.nights>0:
                self.total_price=self.price*self.nights
                print("+"*50)
                print(f"ROOM BOOKED SUCCESSFULLY!!!\nTOTAL PRICE: {self.total_price}")
                print("+"*50)
            else:
                print("NUMBER OF NIGHTS MUST BE GREATER THAN 0 !!!")

        else:
            print("+"*50)
            print("ROOM ALREADY BOOKED !!!")
            print("+"*50)
    def check(self):
       
        if self.room_no in Hotel_Room.booked:
            print("+"*50)
            print(f"ROOM NO: {self.room_no}\nROOM TYPE: {self.type}\nROOM PRICE: {self.price}\nROOM STATUS: BOOKED")
            print("+"*50)
        else:
            print("+"*50)
            print(f"ROOM NO: {self.room_no}\nROOM TYPE: {self.type}\nROOM PRICE: {self.price}\nROOM STATUS: NOT BOOKED")
            print("+"*50)
    def cancel_booking(self):
        
        if self.room_no in self.booked:
            self.is_booked=False
            Hotel_Room.total_room_booked-=1
            Hotel_Room.booked.remove(self.room_no)
            Hotel_Room.not_booked.append(self.room_no)
            print("+"*50)
            print("BOOKING CANCELLED SUCCESSFULLY !!!")
            print("+"*50)
        
        else:
            print("+"*50)
            print("ROOM NOT BOOKED !!!")
            print("+"*50)

    def display(self):
        print("TOTAL ROOMS BOOKED: ",Hotel_Room.total_room_booked)

    def display_booked_rooms(self):
        if self.room_no in Hotel_Room.booked:   
            print("BOOKED ROOMS: ",self.room_no)

    def display_not_booked_rooms(self):
        if self.room_no in Hotel_Room.not_booked:
            print("NOT BOOKED ROOMS: ",self.room_no)


print(("*"*50))
print("WELCOME TO HOTEL ROOM RESERVATION SYSTEM !!!")
print(("*"*50))
print("ROOM TYPES: \n1. STANDARD\n2. DELUXE")
print(("*"*50))
print("ROOM PRICES: \n1. STANDARD: 1000\n2. DELUXE: 2000")
print(("*"*50))
print("ROOM NUMBERS: 1 TO 100")
print(("*"*50))
while True:
    print("1. BOOK ROOM")
    print("2. CHECK ROOM STATUS")
    print("3. CANCEL BOOKING")
    print("4. DISPLAY TOTAL ROOMS BOOKED")
    print("5. DISPLAY BOOKED ROOMS")
    print("6. DISPLAY NOT BOOKED ROOMS")
    print("7. EXIT")

    choice= int(input("ENTER YOUR CHOICE: "))

    if choice==1:
        room_no=int(input("ENTER ROOM NUMBER TO BOOK: "))
        type=input("ENTER ROOM TYPE: ").upper()
        price=float(input("ENTER ROOM PRICE: "))
        room= Hotel_Room(room_no,type,price)
        room.book_room()

    elif choice==2:
        room_no=int(input("ENTER ROOM NUMBER TO CHECK STATUS: "))
        type=input("ENTER ROOM TYPE: ").upper()
        price=float(input("ENTER ROOM PRICE: "))
        room= Hotel_Room(room_no,type,price)
        room.check()

    elif choice==3:
        room_no=int(input("ENTER ROOM NUMBER TO CANCEL BOOKING: "))
        type=input("ENTER ROOM TYPE: ").upper()
        price=float(input("ENTER ROOM PRICE: "))
        room= Hotel_Room(room_no,type,price)
        room.cancel_booking()

    elif choice==4:
        room.display()

    elif choice==5:
        room_no=int(input("ENTER ROOM NUMBER TO DISPLAY BOOKED ROOMS: "))
        type=input("ENTER ROOM TYPE: ").upper()
        price=float(input("ENTER ROOM PRICE: "))
        room= Hotel_Room(room_no,type,price)
        room.display_booked_rooms()

    elif choice==6:
        room_no=int(input("ENTER ROOM NUMBER TO DISPLAY NOT BOOKED ROOMS: "))
        type=input("ENTER ROOM TYPE: ").upper()
        price=float(input("ENTER ROOM PRICE: ")) 
        room= Hotel_Room(room_no,type,price)
        room.display_not_booked_rooms()

    elif choice==7:
        print("THANK YOU FOR USING HOTEL ROOM RESERVATION SYSTEM !!!")
        break

    else:
        print("INVALID CHOICE !!!")'''


# Question 3: Safe Division Calculator with History Log

'''class calculation:

    history=[]

    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2

    def divide(self):
        if self.num2==0:
            print("DIVISION BY ZERO IS NOT ALLOWED !!!")
            return None
        else:
            result=self.num1/self.num2
            print(f"RESULT: {result}")
            calculation.history.append(f"{self.num1}/{self.num2}={result}")
            return result

    def display_history(self):
        if len(calculation.history)==0:
            print("NO HISTORY AVAILABLE !!!")
        else:
            print("HISTORY: ")
            for i in calculation.history:
                print(i)

    def clear_history(self):
        calculation.history.clear()
        print("HISTORY CLEARED SUCCESSFULLY !!!")

    def display(self):
        print("1. DIVIDE")
        print("2. DISPLAY HISTORY")
        print("3. CLEAR HISTORY")
        print("4. EXIT")

calculate=calculation(float(input("ENTER FIRST NUMBER: ")),float(input("ENTER SECOND NUMBER: ")))
while True:
        calculate.display()

        choice= int(input("ENTER YOUR CHOICE: "))

        if choice==1:
            calculate.divide()

        elif choice==2:
            calculate.display_history()

        elif choice==3:
            calculate.clear_history()

        elif choice==4:
            print("THANK YOU FOR USING SAFE DIVISION CALCULATOR WITH HISTORY LOG !!!")
            break

        else:
            print("INVALID CHOICE !!!")'''
