import requests

from django.http import JsonResponse
from django.views.decorators.http import require_GET

url = "https://geocoding-api.open-meteo.com/v1/search"


@require_GET
def meteo(request):
    params = {
        "name": request.GET.get("city"),
        "count": request.GET.get("count", 10),
        "language": request.GET.get("language", "uk"),
        "format": "json",
    }

    if not params["name"]:
        return JsonResponse(
            {"error": "Parameter 'city' is required"},
            status=400,
        )

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10,
        )
        response.raise_for_status()
        return JsonResponse(response.json())
    except requests.exceptions.Timeout:
        return JsonResponse(
            {"error": "External API timeout"},
            status=504,
        )

    except requests.exceptions.RequestException as error:
        return JsonResponse(
            {"error": str(error)},
            status=502,
        )
