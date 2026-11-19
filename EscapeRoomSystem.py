import datetime
from PricingManager import PricingManager
import display_messages
import ValidationAndHelpers as validation
from Room import Room
from PricingManager import PricingManager
from DataManager import DataManager
from BookingManager import BookingManager
from ReportManager import ReportManager


class EscapeRoomSystem:
    def __init__(self):
        self.data_manager = DataManager()
        self.rooms = self.data_manager.load_rooms()
        self.bookings = self.data_manager.load_bookings()
        pricing_manager = PricingManager()
        self.booking_manager = BookingManager(self.rooms, self.bookings, pricing_manager)
        self.report_manager = ReportManager(self.rooms, self.bookings)

    def save_data(self):
        self.data_manager.save_rooms(self.rooms)
        self.data_manager.save_bookings(self.bookings)

    def run(self):
        user_choice = ""
        while user_choice != "4":
            user_choice = input(display_messages.menu_message())
            match user_choice:
                case "1":
                    self._manage_rooms()
                case "2":
                    self._manage_invitations()
                case "3":
                    self._manage_reports()
                case "4":
                    self.save_data()
                case _:
                    print("wrong choice please try again! ")


    def _manage_rooms(self):
        user_choice = ""
        while user_choice != "6":
            user_choice = input(display_messages.rooms_message())
            match user_choice:
                case "1":
                    self._display_rooms(self.rooms)
                case "2":
                    id_choice = input("please enter room id: ")
                    self._show_room_by_id(id_choice)
                case "3":
                    room_details = input("""enter:<name>,<difficulty(easy/medium/hard)>,
<duration>,<min capacity>,<max capacity>,<ticket price>: """)
                    self._add_new_room(room_details)
                case "4":
                    self._update_room_details()
                case "5":
                    self._update_room_status()
                case "6":
                    ...
                case _:
                    print("wrong choice please try again! ")

    def _display_rooms(self, rooms):
        message = ""
        for room in rooms:
            message += f"""
        room_id:{room.room_id},
        name:{room.name},
        difficulty:{room.difficulty},
        duration:{room.duration},
        min_players:{room.min_players},
        max_players:{room.max_players},
        price_per_player:{room.price_per_player},
        is_active:{room.is_active}

        """
        print(message)

    def _show_room_by_id(self, id_choice):
        try:
            room = validation.validate_room_id(id_choice, self.rooms)
        except ValueError as e:
            print(f"error:{e}")
        else:
            self._display_rooms([room])

    def _get_next_room_id(self):
        if not self.rooms:
            return "R001"
        last_room_id = self.rooms[-1].room_id
        formatted_num = str(int(last_room_id[1:]) + 1).zfill(3)
        return f"R{formatted_num}"

    def _add_new_room(self, room_details):
        try:
            name, difficulty, duration, min_players, max_players, price_per_player = \
                validation.validate_room_details(room_details)
        except ValueError as e:
            print(f"error:{e}")
        else:
            room_id = self._get_next_room_id()
            new_room = Room(
                room_id=room_id,
                name=name,
                difficulty=difficulty,
                duration=int(duration),
                min_players=int(min_players),
                max_players=int(max_players),
                price_per_player=int(price_per_player),
                is_active=True
            )
            self.rooms.append(new_room)
            self.save_data()

    def _update_room_details(self):
        room_id = input("please enter room id: ")
        try:
            room = validation.validate_room_id(room_id, self.rooms)
        except ValueError as e:
            print(f"error:{e}")
            return

        user_choice = input(display_messages.update_message())
        match user_choice:
            case "1":
                new_name = input("enter new name: ")
                try:
                    validation.validate_name(new_name)
                    room.name = new_name
                except ValueError as e:
                    print(f"error:{e}")
            case "2":
                difficulty = input("enter new difficulty val: ")
                try:
                    validation.validate_difficulty(difficulty)
                    room.difficulty = difficulty
                except ValueError as e:
                    print(f"error:{e}")
            case "3" | "4" | "5" | "6":
                new_value = input("enter new value: ")
                try:
                    validation.validate_num_vals(new_value)
                    val = int(new_value)
                    match user_choice:
                        case "3":
                            room.duration = val
                        case "4":
                            if val > room.max_players:
                                raise ValueError("min players cannot exceed max players! ")
                            room.min_players = val
                        case "5":
                            if val < room.min_players:
                                raise ValueError("max players cannot be less than min players! ")
                            room.max_players = val
                        case "6":
                            room.price_per_player = val
                except ValueError as e:
                    print(f"error:{e}")
            case _:
                print("wrong choice! ")
        self.save_data()

    def _update_room_status(self):
        room_id = input("enter room id: ")
        try:
            room = validation.validate_room_id(room_id, self.rooms)
        except ValueError as e:
            print(f"error:{e}")
            return

        if room.is_active:
            room.deactivate()
        else:
            room.activate()
        self.save_data()


    def _manage_invitations(self):
        user_choice = ""
        while user_choice != "8":
            user_choice = input(display_messages.bookings_manager())
            match user_choice:
                case "1":
                    self._create_new_booking_ui()
                case "2":
                    self._show_all_bookings(self.bookings)
                case "3":
                    booking_id = input("please enter booking id: ")
                    try:
                        validation.validate_booking_id_format(booking_id)
                        booking = self.booking_manager.get_booking(booking_id)
                        if not booking:
                            raise ValueError("booking does not exists! ")
                        self._show_booking(booking)
                    except ValueError as e:
                        print(f"error: {e}")
                case "4":
                    name = input("please enter customer name: ")
                    try:
                        validation.validate_name(name)
                        found = self.booking_manager.get_customer_bookings(name)
                        self._show_all_bookings(found)
                    except ValueError as e:
                        print(f"error: {e}")
                case "5":
                    user_date = input("please enter date: ")
                    try:
                        validation.validate_legal_date(user_date)
                        found = self.booking_manager.get_bookings_by_date(user_date)
                        self._show_all_bookings(found)
                    except ValueError as e:
                        print(f"error:{e}")
                case "6":
                    self._update_booking_ui()
                case "7":
                    self._cancel_booking_ui()
                case "8":
                    ...
                case _:
                    print("wrong choice! ")

    def _create_new_booking_ui(self):
        room_id = input("enter room id: ")
        user_input = input("enter name,date(yyyy-mm-dd),start time(hh:mm),num of players: ")
        try:
            name, booking_date, start_time, num_players = user_input.split(",")
        except ValueError:
            print("error:wrong format! ")
            return

        success, message, _ = self.booking_manager.create_booking(
            name, room_id, booking_date, start_time, num_players
        )
        if success:
            self.save_data()
            print(message)
        else:
            print(f"error:{message}")

    def _show_all_bookings(self, bookings_list):
        booking_counter = 1
        for booking in bookings_list:
            print(f"""        ===booking number {booking_counter}===""")
            self._show_booking(booking)
            booking_counter += 1

    def _show_booking(self, booking):
        print(f"""    
        booking_id:{booking.booking_id},
        customer_name:{booking.customer_name},
        room_id:{booking.room_id},
        booking_date:{booking.booking_date},
        start_time:{booking.start_time},
        players:{booking.players},
        total_price:{booking.total_price},
        status:{booking.status},
        cancellation_fee:{booking.cancellation_fee}
            
        """)

    def _update_booking_ui(self):
        booking_id = input("please enter booking id: ")
        try:
            validation.validate_booking_id_format(booking_id)
            booking = self.booking_manager.get_booking(booking_id)
            if not booking:
                raise ValueError("booking does not exists! ")
        except ValueError as e:
            print(f"error:{e}")
            return

        user_choice = input(display_messages.update_booking_message())
        new_date = booking.booking_date
        new_time = booking.start_time
        new_players = booking.players

        match user_choice:
            case "1":
                new_date = input("please enter new date: ")
            case "2":
                new_time = input("please enter new time: ")
            case "3":
                new_players = input("please enter new num of players: ")
            case _:
                print("wrong choice! ")
                return

        success, message = self.booking_manager.update_booking(booking_id, new_date, new_time, new_players)
        if success:
            self.save_data()
            print(message)
        else:
            print(f"error:{message}")

    def _cancel_booking_ui(self):
        booking_id = input("please enter booking id: ")
        success, message = self.booking_manager.cancel_booking(booking_id, datetime.datetime.now())
        if success:
            self.save_data()
            print(message)
        else:
            print(f"error:{message}")


    def _manage_reports(self):
        user_choice = ""
        while user_choice != "8":
            user_choice = input(display_messages.reports_manager())
            match user_choice:
                case "1":
                    print("===total active bookings===")
                    print(f"{self.report_manager.count_active_bookings()}")
                case "2":
                    print("===total canceled bookings===")
                    print(f"{self.report_manager.count_cancelled_bookings()}")
                case "3":
                    print("===total income from active bookings===")
                    print(f"{self.report_manager.calculate_total_revenue()}")
                case "4":
                    print("===total fee from canceled bookings===")
                    print(f"{self.report_manager.calculate_cancellation_revenue()}")
                case "5":
                    print("===most popular room===")
                    popular_room = self.report_manager.get_most_popular_room()
                    if popular_room:
                        print(f"{popular_room.room_id} - {popular_room.name}")
                    else:
                        print("None")
                case "6":
                    print("===number of bookings in each room===")
                    for room in self.rooms:
                        count = self.report_manager.get_room_booking_count(room.room_id)
                        print(f"room {room.room_id}")
                        print(f"number of bookings: {count}")
                case "7":
                    room_id = input("please enter room id: ")
                    user_date = input("please enter a specific date: ")
                    try:
                        validation.validate_room_id(room_id, self.rooms)
                        validation.validate_legal_date(user_date)
                        percentage = self.report_manager.calculate_occupancy(room_id, user_date)
                        print(f"the percentage is: {percentage}%")
                    except ValueError as e:
                        print(f"error:{e}")
                case "8":
                    ...
                case _:
                    print("invalid choice! ")