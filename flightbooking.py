class Flight:
    def _init_(self, flight_number, destination, capacity, booked_seats = None):
        self.flight_number = flight_number
        self.destination = destination
        self.capacity = capacity
        self.booked_seats = booked_seats if booked_seats is not None else []

    def book_seat(self):
        seat = int(input("Type your preferred seat number"))
        if seat in self.booked_seats:
            print("Seat already booked")
        else:
            print("Seat successfully booked")
        self.booked_seats.append(seat)
    
    def cancel_seat(self):
        canceled_seat = int(input("Type seat number to cancel"))
        if canceled_seat in self.booked_seats:
            self.booked_seats.remove(canceled_seat)
            print("Seat cancelled")
        elif canceled_seat not in self.booked_seats:
            print("Seat does not exist")
        else:
            print("Seat not found")

    def available_seats(self):
        remaining_seats = self.capacity - len(self.booked_seats)
        print(f"{remaining_seats} are left.")


class Passenger:
    def _init_(self, name, passport_number):
        self.name = name
        self.passport_number = passport_number

    def book_flight(self, flight):
        flight.book_seat()
        print(f"{self.name} with passport number {self.passport_number}, your flight has been successfully booked")