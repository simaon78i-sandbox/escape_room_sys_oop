import datetime
import ValidationAndHelpers as validation
from Booking import Booking


class BookingManager:
    def __init__(self, rooms, bookings, pricing_manager):
        self.rooms = rooms
        self.bookings = bookings
        self.pricing_manager = pricing_manager

    def _get_next_booking_id(self):
        if not self.bookings:
            return "B001"
        last_id = self.bookings[-1].booking_id
        return "B" + str(int(last_id[1:]) + 1).zfill(3)

    def _find_room(self, room_id):
        for room in self.rooms:
            if room.room_id == room_id:
                return room
        return None

    def check_availability(self, room_id, booking_date, start_time, exclude_booking_id=None):
        room = self._find_room(room_id)
        if not room:
            return False

        time_hour, time_minutes = start_time.split(":")
        our_year, our_month, our_day = booking_date.split("-")

        for booking in self.bookings:
            if booking.status == "Cancelled":
                continue
            if exclude_booking_id and booking.booking_id == exclude_booking_id:
                continue

            booking_room = self._find_room(booking.room_id)
            if not booking_room:
                continue

            hour, minutes = booking.start_time.split(":")
            year, month, day = booking.booking_date.split("-")

            if year == our_year and month == our_month and day == our_day and \
               validation.check_dates_too_close(hour, minutes, booking_room.duration,
                                                time_hour, time_minutes, room.duration):
                return False
        return True

    def create_booking(self, customer_name, room_id, booking_date, start_time, players):
        try:
            validation.validate_name(customer_name)
            validation.validate_date_format(booking_date, start_time)
            room = validation.validate_room_id(room_id, self.rooms)
            if not room.is_active:
                raise ValueError("room is not active! ")
            validation.validate_num_vals(players)
            if not room.is_valid_players(players):
                raise ValueError("room capacity isn't suited for this amount! ")
            if not self.check_availability(room_id, booking_date, start_time):
                raise ValueError("this date are already taken! ")
            validation.validate_activity_hours(room, start_time)

            total_price = self.pricing_manager.calculate_price(room, int(players), booking_date)
            booking = Booking(
                booking_id=self._get_next_booking_id(),
                customer_name=customer_name,
                room_id=room_id,
                booking_date=booking_date,
                start_time=start_time,
                players=int(players),
                total_price=total_price,
                status="Active",
                cancellation_fee=0.0
            )
            self.bookings.append(booking)
            return True, "Booking created successfully!", booking
        except ValueError as e:
            return False, str(e), None

    def get_booking(self, booking_id):
        for booking in self.bookings:
            if booking.booking_id == booking_id:
                return booking
        return None

    def get_customer_bookings(self, customer_name):
        return [booking for booking in self.bookings if booking.customer_name == customer_name]

    def get_bookings_by_date(self, booking_date):
        return [booking for booking in self.bookings if booking.booking_date == booking_date]

    def update_booking(self, booking_id, booking_date, start_time, players):
        try:
            validation.validate_booking_id_format(booking_id)
            booking = self.get_booking(booking_id)
            if not booking:
                raise ValueError("booking does not exists! ")
            if booking.status == "Cancelled":
                raise ValueError("cannot update a cancelled booking! ")

            room = validation.validate_room_id(booking.room_id, self.rooms)
            validation.validate_legal_date(booking_date)
            validation.validate_date_format(booking_date, start_time)
            validation.validate_activity_hours(room, start_time)
            validation.validate_num_vals(players)
            if not room.is_valid_players(players):
                raise ValueError("room capacity isn't suited for this amount! ")

            if not self.check_availability(booking.room_id, booking_date, start_time, exclude_booking_id=booking_id):
                raise ValueError("this date are already taken! ")

            new_price = self.pricing_manager.calculate_price(room, int(players), booking_date)
            booking.update_details(booking_date, start_time, int(players), new_price)
            return True, "Booking updated successfully!"
        except ValueError as e:
            return False, str(e)

    def cancel_booking(self, booking_id, current_datetime):
        try:
            validation.validate_booking_id_format(booking_id)
            booking = self.get_booking(booking_id)
            if not booking:
                raise ValueError("booking does not exists! ")
            if booking.status == "Cancelled":
                raise ValueError("booking is already cancelled! ")

            year, month, day = booking.booking_date.split("-")
            hour, minute = booking.start_time.split(":")
            booking_dt = datetime.datetime(int(year), int(month), int(day), int(hour), int(minute))
            if booking_dt <= current_datetime:
                raise ValueError("cannot cancel a booking after its start time! ")

            fee = self.pricing_manager.calculate_cancellation_fee(booking, current_datetime)
            booking.cancel(fee)
            return True, f"Booking cancelled successfully! Cancellation fee: {fee}"
        except ValueError as e:
            return False, str(e)