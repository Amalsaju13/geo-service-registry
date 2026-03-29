import math
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import User
from .serializers import UserSerializer

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    return 2 * R * math.asin(math.sqrt(a))


@api_view(['POST'])
def create_user(request):
    s = UserSerializer(data=request.data)
    if s.is_valid():
        s.save()
        return Response(s.data)
    return Response(s.errors, status=400)


@api_view(['GET'])
def get_users(request):
    users = User.objects.all()
    return Response(UserSerializer(users, many=True).data)


# @api_view(['PATCH'])
# def update_user(request, id):
#     user = get_object_or_404(User, id=id)
#     s = UserSerializer(user, data=request.data, partial=True)
#     if s.is_valid():
#         s.save()
#         return Response(s.data)
#     return Response(s.errors, status=400)
#
#
# @api_view(['DELETE'])
# def delete_user(request, id):
#     user = get_object_or_404(User, id=id)
#     user.delete()
#     return Response({"msg": "deleted"})
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import User
import json

@api_view(['PATCH', 'DELETE'])
def user_detail(request, id):
    user = get_object_or_404(User, id=id)

    if request.method == 'PATCH':
        data = request.data
        user.name = data.get('name', user.name)
        user.latitude = data.get('latitude', user.latitude)
        user.longitude = data.get('longitude', user.longitude)
        user.service_radius = data.get('service_radius', user.service_radius)
        user.save()
        return Response({"msg": "updated"})

    elif request.method == 'DELETE':
        user.delete()
        return Response({"msg": "deleted"})


@api_view(['GET'])
def search_users(request):
    try:
        lat = float(request.GET.get('lat'))
        lon = float(request.GET.get('long'))
    except:
        return Response({"error": "Invalid input"}, status=400)

    result = []
    for u in User.objects.all():
        if haversine(lat, lon, u.latitude, u.longitude) <= u.service_radius:
            result.append(UserSerializer(u).data)

    return Response(result)