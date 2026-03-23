from rest_framework.views import APIView
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from .serializers import LoginSerializer

class check_login(APIView):

    @swagger_auto_schema(
        operation_description="User Login",
        request_body=LoginSerializer,
        responses={200: "Login success", 400: "Invalid credentials"}
    )
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']

            # Dummy authentication
            if username == "admin" and password == "1234":
                return Response({"message": "Login successful"})
            else:
                return Response(
                    {"error": "Invalid username or password"},
                    status=status.HTTP_401_UNAUTHORIZED
                )
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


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