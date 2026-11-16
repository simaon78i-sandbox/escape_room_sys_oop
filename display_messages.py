def menu_message():
    return """
    === escape room ===
    
    1. rooms
    2. invitations
    3.reports
    4.exit
    please choose:

    """


def rooms_message():
    return """
    === rooms manager ===
    
    1.show all rooms
    2.show details by room id
    3.add new room
    4.update room by id
    5.turn a room on/off 
    6.back to the main menu
    
    """


def update_message():
    return """
    ===update room===
    1.update name
    2.update difficulty
    3.update duration
    4.update minimum players
    5.update max plyers
    6.update price
    please choose:

    """


def bookings_manager():
    return """
    ===bookings manager===
    1.create new booking
    2.show all bookings
    3.search booking by id
    4.search booking by client
    5.show bookings by date
    6.update booking by id
    7.cancel booking
    8.back to the main menu
    please choose: 
    
    """


def update_booking_message():
    return """
    ===update booking===
    1.update date
    2.update start hour
    3.update num of players
    please choose:

    """


def reports_manager():
    display = """
    ===Reports===

    1.total active bookings
    2.total canceled bookings
    3.total income from active bookings
    4.total fee from canceled bookings
    5.most popular room
    6.number of bookings in each room
    7.percentage of capacity in a specific room
    8.back to the main menu

    please choose:
    
    """
    return display