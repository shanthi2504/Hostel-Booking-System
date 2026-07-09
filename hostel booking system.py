# HOSTEL BOOKING SYSTEM

class Hostel:
    def __init__(self, hostel_name, student_name, room_number,
                 room_type, check_in, check_out,
                 mobile, address, amount, booking_status):

        self.hostel_name = hostel_name
        self.student_name = student_name
        self.room_number = room_number
        self.room_type = room_type
        self.check_in = check_in
        self.check_out = check_out
        self.mobile = mobile
        self.address = address
        self.amount = amount
        self.booking_status = booking_status

    def booking_details(self):
        print("\n========== BOOKING DETAILS ==========")
        print("Hostel Name   :", self.hostel_name)
        print("Student Name  :", self.student_name)
        print("Room Number   :", self.room_number)
        print("Room Type     :", self.room_type)
        print("Check In      :", self.check_in)
        print("Check Out     :", self.check_out)
        print("Mobile Number :", self.mobile)
        print("Address       :", self.address)
        print("Amount        :", self.amount)
        print("Booking Status:", self.booking_status)
        print("=" * 50)


class HostelManagement:
    def __init__(self):
        self.bookings = []

    # CREATE
    def add_booking(self):
        hostel_name = input("Enter Hostel Name: ")
        student_name = input("Enter Student Name: ")
        room_number = input("Enter Room Number: ")
        room_type = input("Enter Room Type (Single/Double): ")
        check_in = input("Enter Check In Date: ")
        check_out = input("Enter Check Out Date: ")
        mobile = input("Enter Mobile Number: ")
        address = input("Enter Address: ")
        amount = float(input("Enter Booking Amount: "))
        booking_status = input("Enter Booking Status (Booked/Cancelled): ")

        booking = Hostel(
            hostel_name,
            student_name,
            room_number,
            room_type,
            check_in,
            check_out,
            mobile,
            address,
            amount,
            booking_status
        )

        self.bookings.append(booking)
        print("\nBooking Added Successfully!")

    # READ
    def view_bookings(self):
        if len(self.bookings) == 0:
            print("\nNo Bookings Available!")
        else:
            for booking in self.bookings:
                booking.booking_details()

    # SEARCH
    def search_booking(self):
        student_name = input("Enter Student Name to Search: ")

        for booking in self.bookings:
            if booking.student_name.lower() == student_name.lower():
                booking.booking_details()
                return

        print("\nBooking Not Found!")

    # UPDATE
    def update_booking_status(self):
        student_name = input("Enter Student Name: ")

        for booking in self.bookings:
            if booking.student_name.lower() == student_name.lower():
                status = input("Enter New Booking Status: ")
                booking.booking_status = status
                print("\nBooking Status Updated Successfully!")
                return

        print("\nBooking Not Found!")

    # DELETE
    def delete_booking(self):
        student_name = input("Enter Student Name to Delete Booking: ")

        for booking in self.bookings:
            if booking.student_name.lower() == student_name.lower():
                self.bookings.remove(booking)
                print("\nBooking Deleted Successfully!")
                return

        print("\nBooking Not Found!")


system = HostelManagement()

while True:
    print("\n===== HOSTEL BOOKING SYSTEM =====")
    print("1. Add Booking")
    print("2. View All Bookings")
    print("3. Search Booking")
    print("4. Update Booking Status")
    print("5. Delete Booking")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        system.add_booking()

    elif choice == "2":
        system.view_bookings()

    elif choice == "3":
        system.search_booking()

    elif choice == "4":
        system.update_booking_status()

    elif choice == "5":
        system.delete_booking()

    elif choice == "6":
        print("\nThank you for using HOSTEL BOOKING SYSTEM!")
        break

    else:
        print("\nInvalid Choice! Please try again.")
