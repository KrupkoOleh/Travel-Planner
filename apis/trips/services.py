import requests
from rest_framework.exceptions import ValidationError


def search_places_in_api(query):
    url = "https://api.artic.edu/api/v1/artworks/search"
    params = {
        'q': query,
        'limit': 5,
        'fields': 'id,title'
    }
    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        return response.json().get('data', [])
    except requests.RequestException:
        return []


def find_artwork_id_by_query(query):
    results = search_places_in_api(query)
    if results:
        return results[0]['id']
    return None


def validate_artic_place(place_id):
    url = f"https://api.artic.edu/api/v1/artworks/{place_id}"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 404:
            raise ValidationError(f"Place with ID {place_id} not found "
                                  f"in Art Institute of Chicago API.")
        response.raise_for_status()
    except requests.RequestException as e:
        raise ValidationError(f"Error checking location in "
                              f"Art Institute of Chicago API: {e}")
