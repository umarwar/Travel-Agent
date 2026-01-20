```bash
python -m venv myenv
myenv/Scripts/activate
```

```bash
pip install -r requirements.txt
```

```bash
uvicorn main:app --reload
```

- Endpoint: **/complete_search**
- Method: **POST**
- Request Body:
```bash
{
    "origin": "JFK",  # (Airport Code)
    "destination": "LAX",  # (City or Airport Code)
    "check_in_date": "2025-04-29", # Dates format: (YYYY-MM-DD) 
    "check_out_date": "2025-04-30",
    "generate_itinerary": "True"
}
```