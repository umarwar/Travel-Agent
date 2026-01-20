from fastapi import FastAPI
from models import (
    FlightRequest,
    AIResponse,
    HotelRequest,
    ItineraryRequest,
    CompleteSearchRequest,
)
from format_data import (
    format_travel_data,
    convert_flight_dict_to_model,
    convert_hotel_dict_to_model,
)
from services.flight_hotel_services import search_flights, search_hotels
from services.agents_services import get_ai_recommendation, generate_itinerary

app = FastAPI(title="Travel Planning API")


@app.post("/search_flights/", response_model=AIResponse)
async def get_flight_recommendations(flight_request: FlightRequest):
    flights = await search_flights(flight_request)
    flights_text = format_travel_data("flights", flights)
    ai_recommendation = await get_ai_recommendation("flights", flights_text)
    flight_models = [convert_flight_dict_to_model(flight) for flight in flights]
    return AIResponse(flights=flight_models, ai_flight_recommendation=ai_recommendation)


@app.post("/search_hotels/", response_model=AIResponse)
async def get_hotel_recommendations(hotel_request: HotelRequest):
    hotels = await search_hotels(hotel_request)
    hotels_text = format_travel_data("hotels", hotels)
    ai_recommendation = await get_ai_recommendation("hotels", hotels_text)
    hotel_models = [convert_hotel_dict_to_model(hotel) for hotel in hotels]
    return AIResponse(hotels=hotel_models, ai_hotel_recommendation=ai_recommendation)


@app.post("/generate_itinerary/", response_model=AIResponse)
async def get_itinerary(itinerary_request: ItineraryRequest):
    itinerary = await generate_itinerary(
        itinerary_request.destination,
        itinerary_request.flights,
        itinerary_request.hotels,
        itinerary_request.check_in_date,
        itinerary_request.check_out_date,
    )
    return AIResponse(itinerary=itinerary)


@app.post("/complete_search", response_model=AIResponse)
async def complete_travel_search(request: CompleteSearchRequest):
    flight_request = FlightRequest(
        origin=request.origin,
        destination=request.destination,
        outbound_date=request.check_in_date,
        return_date=request.check_out_date,
    )
    flights = await search_flights(flight_request)
    flights_text = format_travel_data("flights", flights)
    flight_recommendation = await get_ai_recommendation("flights", flights_text)
    flight_models = [convert_flight_dict_to_model(flight) for flight in flights]

    hotel_request = HotelRequest(
        location=request.destination,
        check_in_date=request.check_in_date,
        check_out_date=request.check_out_date,
    )
    hotels = await search_hotels(hotel_request)
    hotels_text = format_travel_data("hotels", hotels)
    hotel_recommendation = await get_ai_recommendation("hotels", hotels_text)
    hotel_models = [convert_hotel_dict_to_model(hotel) for hotel in hotels]

    itinerary = ""
    if request.generate_itinerary:
        itinerary = await generate_itinerary(
            request.destination,
            flights_text,
            hotels_text,
            request.check_in_date,
            request.check_out_date,
        )

    return AIResponse(
        flights=flight_models,
        hotels=hotel_models,
        ai_flight_recommendation=flight_recommendation,
        ai_hotel_recommendation=hotel_recommendation,
        itinerary=itinerary,
    )
