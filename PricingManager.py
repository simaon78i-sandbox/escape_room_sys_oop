import datetime

class PricingManager:

    def calculate_price(room,players,booking_date):
        total_price = room["price"] *players
        if players >7:
            total_price-= total_price*0.15
        elif players>4:
            total_price -=total_price*0.1
        year,month,day = booking_date.split("-")
        date_obj = datetime.date(year,month,day)
        if date_obj.isoweekday() in ["5","6"]:
            total_price+= total_price*0.15
        return round(total_price,2)
    
    def calculate_cancellation_fee(booking,current_datetime):
        year,month,day,hour,minute = booking["booking_date"].\
            split("-"),booking["start_time"].split(":")
        book_date_time = datetime.date(year,month,day,hour,minute)
        diff = book_date_time-current_datetime
        if diff<datetime.timedelta(hours=24):
            return booking["total_price"] *0.25
        elif diff<datetime.timedelta(hours=6):
            return booking["total_price"]*0.5
        return 0

