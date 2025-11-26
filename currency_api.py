import requests

def get_conversion_rate(from_currency, to_currency):
    """Fetches the conversion rate purely. Returns float or None on error."""
    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency.upper()}"
    
    try:
        response = requests.get(url)
        response.raise_for_status() # Check for HTTP errors
        data = response.json()
        
        if to_currency.upper() in data["rates"]:
            return data["rates"][to_currency.upper()]
        else:
            return None # Currency not found
            
    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")
        return None


