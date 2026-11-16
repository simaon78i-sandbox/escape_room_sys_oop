import datetime


def validate_room_id(id_choice, rooms):
    if not id_choice.startswith("R") or not id_choice[1:].isdigit():
        raise ValueError("id in wrong format! ")
    return validate_id_exists(rooms, id_choice)


def validate_id_exists(rooms, id_choice):
    for room in rooms:
        if room.room_id == id_choice:
            return room
    raise ValueError("room does not exists! ")


def validate_room_details(room_details):
    try:
        name, difficulty, duration, min_players, max_players, price_per_player = room_details.split(",")
        validate_name(name)
        validate_difficulty(difficulty)
        validate_num_vals(duration, min_players, max_players, price_per_player)
        if int(min_players) > int(max_players):
            raise ValueError("min players cannot exceed max players! ")
    except ValueError as e:
        raise ValueError(e)
    return name, difficulty, duration, min_players, max_players, price_per_player


def validate_num_vals(*nums):
    for num in nums:
        try:
            val = int(num)
        except ValueError:
            raise ValueError("invalid format! ")
        if val <= 0:
            raise ValueError("amount of people and price must be positive! ")


def validate_difficulty(difficulty):
    if difficulty not in ["easy", "medium", "hard"]:
        raise ValueError("difficulty can be only easy/medium/hard! ")


def validate_name(name):
    if not name or not name.strip():
        raise ValueError("name cannot be empty! ")


def validate_activity_hours(room, time):
    try:
        hour, minutes = time.split(":")
        duration = room.duration / 60
        numeric_minutes = int(minutes) / 60
        numeric_hour = int(hour) + numeric_minutes + duration
    except ValueError:
        raise ValueError("time in wrong format! ")
    if int(hour) < 10 or numeric_hour > 22:
        raise ValueError("the escape room is available only between 10:00-22:00! ")


def validate_date_format(date_str, time_str):
    try:
        year, month, day = date_str.split("-")
        hour, minutes = time_str.split(":")
    except ValueError:
        raise ValueError("invalid date format! ")

    if not (len(year) == 4 and len(month) == 2 and len(day) == 2 and len(hour) == 2 and len(minutes) == 2):
        raise ValueError("invalid date format! ")

    not_valid_february = (month == "02" and int(year) % 4 == 0 and day > "29") \
        or (month == "02" and day > "28" and not int(year) % 4 == 0)
    not_valid_shorter_months = day > "30" and (month in ("04", "06", "09", "11"))
    if month > "12" or month < "01" or day > "31" or day < "01" or hour > "23" or hour < "00" \
            or minutes > "59" or minutes < "00" or not_valid_february or not_valid_shorter_months:
        raise ValueError("invalid date format! ")

    current_now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    cur_date, cur_time = current_now.split()
    cur_year, cur_month, cur_day = cur_date.split("-")
    cur_hour, cur_minute = cur_time.split(":")

    past_year = year < cur_year
    past_month = year == cur_year and month < cur_month
    past_day = year == cur_year and month == cur_month and day < cur_day
    past_hour = year == cur_year and month == cur_month and day == cur_day and hour < cur_hour
    past_minutes = year == cur_year and month == cur_month and day == cur_day and hour == cur_hour and minutes < cur_minute
    if past_year or past_month or past_day or past_hour or past_minutes:
        raise ValueError("cannot book in the past! ")


def check_dates_too_close(hour, minutes, duration, time_hour, time_minutes, time_duration):
    hour, minutes, time_hour, time_minutes = int(hour), int(minutes), int(time_hour), int(time_minutes)
    start_to_start = abs((hour * 60 + minutes) - (time_hour * 60 + time_minutes)) < 15
    end_to_end = abs((hour * 60 + minutes + duration) - (time_hour * 60 + time_minutes + time_duration)) < 15
    start_to_end = abs((hour * 60 + minutes) - (time_hour * 60 + time_minutes + time_duration)) < 15
    end_to_start = abs((hour * 60 + minutes + duration) - (time_hour * 60 + time_minutes)) < 15
    return start_to_start or end_to_end or start_to_end or end_to_start


def validate_booking_id_format(id_choice):
    if not id_choice.startswith("B") or not id_choice[1:].isdigit():
        raise ValueError("id in wrong format! ")


def validate_legal_date(user_date):
    try:
        year, month, day = user_date.split("-")
        int(year), int(month), int(day)
    except ValueError:
        raise ValueError("date is in the wrong format! ")