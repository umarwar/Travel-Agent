import os
import asyncio
import logging
from typing import Dict, Any
from serpapi.google_search import GoogleSearch
from fastapi import HTTPException
from models import FlightRequest, HotelRequest
from dotenv import load_dotenv

load_dotenv()

SERP_API_KEY = os.environ.get("SERPER_API_KEY")

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


async def run_search(params):
    try:
        return await asyncio.to_thread(lambda: GoogleSearch(params).get_dict())
    except Exception as e:
        logger.exception(f"SerpAPI search error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Search API error: {str(e)}")


async def search_flights(flight_request: FlightRequest):
    logger.info(
        f"Searching flights: {flight_request.origin} to {flight_request.destination}"
    )

    params = {
        "api_key": SERP_API_KEY,
        "engine": "google_flights",
        "hl": "en",
        "gl": "us",
        "departure_id": flight_request.origin.strip().upper(),
        "arrival_id": flight_request.destination.strip().upper(),
        "outbound_date": flight_request.outbound_date,
        "return_date": flight_request.return_date,
        "currency": "USD",
    }

    search_results = await run_search(params)
    options = []

    for option in search_results.get("best_flights", []):
        legs = option.get("flights", [])
        if not legs:
            continue

        first_leg = legs[0]
        last_leg = legs[-1]

        flight_option: Dict[str, Any] = {
            "airline": first_leg.get("airline", "N/A"),
            "price": option.get("price", "N/A"),
            "duration": option.get("total_duration", "N/A"),
            "stops": len(option.get("layovers", [])),
            "departure": first_leg.get("departure_airport", {}).get("time", "N/A"),
            "arrival": last_leg.get("arrival_airport", {}).get("time", "N/A"),
            "travel_class": first_leg.get("travel_class", "Economy"),
            "return_date": flight_request.return_date,
            "airline_logo": option.get("airline_logo", ""),
        }
        options.append(flight_option)

    return options


async def search_hotels(hotel_request: HotelRequest):
    logger.info(f"Searching hotels for: {hotel_request.location}")

    params = {
        "api_key": SERP_API_KEY,
        "engine": "google_hotels",
        "q": hotel_request.location,
        "hl": "en",
        "gl": "us",
        "check_in_date": hotel_request.check_in_date,
        "check_out_date": hotel_request.check_out_date,
        "currency": "USD",
    }

    search_results = await run_search(params)
    hotels = search_results.get("properties")
    options = []

    for prop in hotels:
        type_ = prop.get("type", "N/A")
        name = prop.get("name", "N/A")
        hotel_class = prop.get("hotel_class", "")
        rating = prop.get("overall_rating", prop.get("rating", 0.0))
        price = prop.get("rate_per_night", {}).get("lowest") or prop.get("price", "N/A")
        coords = prop.get("gps_coordinates", {})
        location = f"Lat: {coords.get('latitude', 'N/A')}, Long: {coords.get('longitude', 'N/A')}"
        images = prop.get("images", [])
        thumbnail = images[0].get("thumbnail", "") if images else ""
        link = prop.get("link") or prop.get("serpapi_property_details_link", "")

        hotel_option: Dict[str, Any] = {
            "type": type_,
            "name": name,
            "hotel_class": hotel_class,
            "rating": rating,
            "price": price,
            "location": location,
            "thumbnail": thumbnail,
            "link": link,
        }
        if prop.get("amenities"):
            hotel_option["amenities"] = prop["amenities"]
        options.append(hotel_option)

    return options
