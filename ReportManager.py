from datetime import date


class ReportManager:
    def __init__(self, rooms, bookings):
        self.rooms = rooms
        self.bookings = bookings

    def count_active_bookings(self):
        count = 0
        for booking in self.bookings:
            if booking.status == "Active":
                count += 1
        return count

    def count_cancelled_bookings(self):
        count = 0
        for booking in self.bookings:
            if booking.status == "Cancelled":
                count += 1
        return count

    def calculate_total_revenue(self):
        total = 0.0
        for booking in self.bookings:
            if booking.status == "Active":
                total += booking.total_price
        return round(total, 2)

    def calculate_cancellation_revenue(self):
        total = 0.0
        for booking in self.bookings:
            if booking.status == "Cancelled":
                total += booking.cancellation_fee
        return round(total, 2)

    def get_most_popular_room(self):
        rooms_num_dict = {}
        for booking in self.bookings:
            if booking.status == "Active":
                rooms_num_dict[booking.room_id] = rooms_num_dict.get(booking.room_id, 0) + 1

        if not rooms_num_dict:
            return None

        sorted_dict = {key: value for key, value in sorted(
            rooms_num_dict.items(), key=lambda item: item[1], reverse=True
        )}
        most_popular_id = next(iter(sorted_dict))
        for room in self.rooms:
            if room.room_id == most_popular_id:
                return room
        return None

    def get_room_booking_count(self, room_id):
        count = 0
        for booking in self.bookings:
            if booking.room_id == room_id and booking.status == "Active":
                count += 1
        return count

    def calculate_occupancy(self, room_id, booking_date):
        target_room = None
        for room in self.rooms:
            if room.room_id == room_id:
                target_room = room
                break
        if not target_room:
            raise ValueError("room does not exists! ")

        minutes_of_capacity = 0
        year, month, day = booking_date.split("-")
        format_date = date(int(year), int(month), int(day))

        for booking in self.bookings:
            if booking.room_id == room_id and booking.status == "Active":
                b_year, b_month, b_day = booking.booking_date.split("-")
                b_format_date = date(int(b_year), int(b_month), int(b_day))
                if b_format_date == format_date:
                    minutes_of_capacity += target_room.duration + 15

        return round(100 * (minutes_of_capacity / (12 * 60)), 2)