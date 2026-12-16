from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.utils import timezone


def health_check(request):
    return JsonResponse({
        "success": True,
        "message": "Django API is working Now Update Code",
        "data": {
            "status": "healthy",
            "application": "deployment_check",
            "timestamp": timezone.now().isoformat()
        },
        "errors": None
    }, status=200)