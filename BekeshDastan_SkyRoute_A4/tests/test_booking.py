"""Assignment 4. The Assignment 2 booking scenario expressed through page objects."""
from pages.home_page import HomePage
from pages.purchase_page import BookingDetails


# Fictitious data for BlazeDemo only. Never supply a real payment card.
DEMO = BookingDetails(
    passenger="Demo Passenger",
    address="10 Example Street",
    city="Boston",
    state="MA",
    zip_code="02108",
    card_type="Visa",
    card_number="0000000000000000",
    month="12",
    year="2032",
    cardholder="Demo Passenger",
)


def test_book_flight(driver, capture):
    origin, destination = "Boston", "London"
    home = HomePage(driver).open()
    assert home.title == "BlazeDemo"
    home.select_route(origin, destination)
    capture("01 Selected route")

    flights = home.find_flights()
    assert f"Flights from {origin} to {destination}" in flights.route_heading
    capture("02 Matching flights")

    purchase = flights.choose_first_flight()
    purchase.fill_details(DEMO)
    assert purchase.passenger_name == DEMO.passenger
    capture("03 Completed training form")

    confirmation = purchase.purchase()
    assert confirmation.title == "BlazeDemo Confirmation"
    assert confirmation.heading == "Thank you for your purchase today!"
    booking_id = confirmation.reservation_id
    assert booking_id, "The confirmation must include a reservation ID"
    print(f"Reservation ID: {booking_id}")
    capture("04 Reservation confirmation")
