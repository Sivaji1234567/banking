from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.
@csrf_exempt
def hello(request):
    if request.method == 'GET':
        return JsonResponse({"message": "Hello, world!"})
    if request.method == "POST":
        body = json.loads(request.body.decode("utf-8"))
        name = body.get("name")
        return JsonResponse({"message": f"Hello, {name}!"})