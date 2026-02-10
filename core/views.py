from django.utils import timezone
from rest_framework import generics, status, viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Action, Permission, Resource, Role, SessionToken, UserRole
from .permissions import HasResourceActionPermission, IsAdminRole
from .serializers import (
    ActionSerializer,
    LoginSerializer,
    PermissionSerializer,
    RegisterSerializer,
    ResourceSerializer,
    RoleSerializer,
    TokenSerializer,
    UserRoleSerializer,
    UserSerializer,
)


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token = SessionToken.create_for_user(user)
        data = TokenSerializer({'token': token.key, 'user': user}).data
        return Response(data, status=status.HTTP_200_OK)


class LogoutView(APIView):
    def post(self, request):
        token = request.auth
        if isinstance(token, SessionToken):
            token.revoke()
        return Response({'detail': 'Logged out'}, status=status.HTTP_200_OK)


class MeView(APIView):
    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

    def put(self, request):
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request):
        request.user.is_active = False
        request.user.save(update_fields=['is_active'])
        SessionToken.objects.filter(user=request.user, revoked_at__isnull=True).update(revoked_at=timezone.now())
        return Response({'detail': 'Account deactivated'}, status=status.HTTP_200_OK)


class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]


class ResourceViewSet(viewsets.ModelViewSet):
    queryset = Resource.objects.all()
    serializer_class = ResourceSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]


class ActionViewSet(viewsets.ModelViewSet):
    queryset = Action.objects.all()
    serializer_class = ActionSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]


class PermissionViewSet(viewsets.ModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]


class UserRoleViewSet(viewsets.ModelViewSet):
    queryset = UserRole.objects.all()
    serializer_class = UserRoleSerializer
    permission_classes = [IsAuthenticated, IsAdminRole]


class MockDocumentsView(APIView):
    required_resource = 'documents'
    required_action = 'read'
    permission_classes = [IsAuthenticated, HasResourceActionPermission]

    def get(self, request):
        return Response({'items': ['Document A', 'Document B']})


class MockDocumentsCreateView(APIView):
    required_resource = 'documents'
    required_action = 'write'
    permission_classes = [IsAuthenticated, HasResourceActionPermission]

    def post(self, request):
        return Response({'detail': 'Document created'}, status=status.HTTP_201_CREATED)


class MockReportsView(APIView):
    required_resource = 'reports'
    required_action = 'read'
    permission_classes = [IsAuthenticated, HasResourceActionPermission]

    def get(self, request):
        return Response({'items': ['Report X', 'Report Y']})
