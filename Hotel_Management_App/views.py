from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema

class RoomList(APIView):

    @swagger_auto_schema(
        operation_description="Get list of all rooms",
        responses={200: "List of rooms"}
    )
    def get(self, request):
        rooms = [
            {"id": 1, "name": "Deluxe Room"},
            {"id": 2, "name": "Suite Room"},
        ]
        return Response(rooms)