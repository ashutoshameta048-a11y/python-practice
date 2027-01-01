class Hotel_Room:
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
        print("INVALID CHOICE !!!")