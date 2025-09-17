from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.generics import CreateAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated , AllowAny
from .serializers import UserSerializer
from .models import User



login = obtain_auth_token


class Logout(APIView):
    permission_classes = (IsAuthenticated, )

    def post(self , request):
        request.user.auth_token.delete()
        return Response({'message' : f'Bye {request.user.username}!'} , status=204)


class Register(CreateAPIView):
    permission_classes = (AllowAny , )
    queryset = User.objects.all()
    serializer_class = UserSerializer
