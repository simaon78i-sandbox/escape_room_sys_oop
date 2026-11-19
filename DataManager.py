import json
from Booking import Booking
from Room import Room

class DataManager:
    rooms_file = "rooms.json"
    bookings_file = "bookings.json"
    
    def load_rooms(self):
        try:
            with open(self.rooms_file,"r",encoding="utf-8") as js:
                rooms = json.load(js)
                new_val = []
                for room in rooms:
                    new_val.append(Room.from_dict(room))
                return new_val
        except FileNotFoundError:
            with open(self.rooms_file,"w",encoding="utf-8") as js:
                json.dump([],js)
            return []
        
    def load_bookings(self):
        try:
            with open(self.bookings_file,"r",encoding="utf-8") as js:
                bookings = json.load(js)
                new_val = []
                for booking in bookings:
                    new_val.append(Booking.from_dict(booking))
                return new_val
        except FileNotFoundError:
            with open(self.bookings_file,"w",encoding="utf-8") as js:
                json.dump([],js)
            return []
        
    def save_rooms(self, rooms):
        lst_of_dicts = map(lambda r:r.to_dict(),rooms)
        with open(self.rooms_file,"w",encoding="utf-8") as js:
            json.dump(lst_of_dicts,js)
        
    def save_bookings(self, bookings):
        lst_of_dicts = map(lambda r:r.to_dict(),bookings)
        with open(self.bookings_file,"w",encoding="utf-8") as js:
            json.dump(lst_of_dicts,js)
    

    
    