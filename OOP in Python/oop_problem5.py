class Train:
    def __init__(self, train_number, from_location, to_location, seats, fare):
        self.train_number = train_number
        self.from_location = from_location
        self.to_location = to_location
        self.seats = seats
        self.fare = fare
    # function to book a ticket
    def book(self, train_number, from_location, to_location):
        print(f"Your ticket has been booked from {self.from_location} to {to_location} in train number : {self.train_number}")
    # function to get number of seats
    def get_seats(self, train_number):
        print(f"Thre are a total of {self.seats} seats left in train number {self.train_number}")
    # function to get fare
    def get_fare(self, train_number):
        print(f"The fare for train number {self.train_number} is {self.fare}")

if __name__=="__main__":
    train_number = int(input("Enter the train number : "))
    from_location = input("Enter the source location : ")
    to_location = input("Enter the destination location : ")
    seats = int(input("Enter the number of seats available : "))
    fare = int(input("Enter the fare : "))
    train = Train(train_number, from_location, to_location, seats, fare)
    # book ticket
    train.book(train_number, from_location, to_location)
    # get number of seats
    train.get_seats(train_number)
    # get the fare
    train.get_fare(train_number)


