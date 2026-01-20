from models import FlightInfo, HotelInfo
from typing import Dict, Any


def format_travel_data(data_type, data_list):
    if not data_list:
        return f"No {data_type} data available."

    formatted_text = f"Available {data_type.capitalize()} Options:\n\n"

    if data_type == "flights":
        for i, flight in enumerate(data_list, 1):
            formatted_text += f"Option {i}:\n"
            # Expecting a dict with normalized keys
            formatted_text += f"  Airline: {flight.get('airline', 'N/A')}\n"
            formatted_text += f"  Price: {flight.get('price', 'N/A')}\n"
            formatted_text += f"  Duration: {flight.get('duration', 'N/A')} minutes\n"
            formatted_text += f"  Stops: {flight.get('stops', 'N/A')}\n"
            formatted_text += f"  Departure: {flight.get('departure', 'N/A')}\n"
            formatted_text += f"  Arrival: {flight.get('arrival', 'N/A')}\n"
            formatted_text += f"  Travel Class: {flight.get('travel_class', 'N/A')}\n"
            formatted_text += f"  Return Date: {flight.get('return_date', 'N/A')}\n\n"

    elif data_type == "hotels":
        for i, hotel in enumerate(data_list, 1):
            formatted_text += f"Option {i}:\n"
            formatted_text += f"  Type: {hotel.get('type', 'N/A')}\n"
            formatted_text += f"  Name: {hotel.get('name', 'N/A')}\n"
            formatted_text += f"  Class: {hotel.get('hotel_class', 'N/A')}\n"
            formatted_text += f"  Rating: {hotel.get('rating', 'N/A')}/5\n"
            formatted_text += f"  Price: {hotel.get('price', 'N/A')}\n"
            formatted_text += f"  Location: {hotel.get('location', 'N/A')}\n"
            formatted_text += f"  Link: {hotel.get('link', 'N/A')}\n\n"
            if hotel.get("amenities"):
                amenities = hotel["amenities"]
                formatted_text += "  Amenities: " + ", ".join(amenities[:5])
                if len(amenities) > 5:
                    formatted_text += f" and {len(amenities) - 5} more"
                formatted_text += "\n\n"

    return formatted_text


def convert_flight_dict_to_model(flight_dict: Dict[str, Any]) -> FlightInfo:
    """Convert flight dictionary to FlightInfo model"""
    if not flight_dict:
        return None

    return FlightInfo(
        airline=flight_dict.get("airline", "Unknown"),
        price=flight_dict.get("price", 0),
        duration=flight_dict.get("duration", 0),
        stops=flight_dict.get("stops", 0),
        departure=flight_dict.get("departure", "N/A"),
        arrival=flight_dict.get("arrival", "N/A"),
        travel_class=flight_dict.get("travel_class", "Economy"),
        return_date=flight_dict.get("return_date", "N/A"),
        airline_logo=flight_dict.get("airline_logo", ""),
    )


def convert_hotel_dict_to_model(hotel_dict: Dict[str, Any]) -> HotelInfo:
    if not hotel_dict:
        return None
    return HotelInfo(
        type_=hotel_dict.get("type", ""),
        name=hotel_dict.get("name", "Unknown"),
        hotel_class=hotel_dict.get("hotel_class", None),
        rating=float(hotel_dict.get("rating", 0.0)),
        price=hotel_dict.get("price", "$0"),
        location=hotel_dict.get("location", "N/A"),
        img_url=hotel_dict.get("thumbnail", None),
        link=hotel_dict.get("link", ""),
        amenities=hotel_dict.get("amenities", []),
    )
