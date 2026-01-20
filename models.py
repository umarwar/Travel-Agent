from pydantic import BaseModel
from typing import List, Optional


class FlightRequest(BaseModel):
    origin: str
    destination: str
    outbound_date: str
    return_date: str


class HotelRequest(BaseModel):
    location: str
    check_in_date: str
    check_out_date: str


class ItineraryRequest(BaseModel):
    destination: str
    check_in_date: str
    check_out_date: str
    flights: str
    hotels: str


class CompleteSearchRequest(BaseModel):
    origin: str
    destination: str
    check_in_date: str
    check_out_date: str
    generate_itinerary: bool = False


class FlightInfo(BaseModel):
    airline: str
    price: int
    duration: int
    stops: int
    departure: str
    arrival: str
    travel_class: str
    return_date: str
    airline_logo: str


class HotelInfo(BaseModel):
    type_: str
    name: str
    hotel_class: Optional[str] = None
    rating: float
    price: str
    location: str
    img_url: Optional[str] = None
    link: str
    amenities: List[str] = []


class AIResponse(BaseModel):
    flights: List[FlightInfo] = []
    hotels: List[HotelInfo] = []
    ai_flight_recommendation: str = ""
    ai_hotel_recommendation: str = ""
    itinerary: str = ""
