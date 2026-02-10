from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ActionViewSet,
    LoginView,
    LogoutView,
    MeView,
    MockDocumentsCreateView,
    MockDocumentsView,
    MockReportsView,
    PermissionViewSet,
    RegisterView,
    ResourceViewSet,
    RoleViewSet,
    UserRoleViewSet,
)

router = DefaultRouter()
router.register('roles', RoleViewSet, basename='role')
router.register('resources', ResourceViewSet, basename='resource')
router.register('actions', ActionViewSet, basename='action')
router.register('permissions', PermissionViewSet, basename='permission')
router.register('user-roles', UserRoleViewSet, basename='user-role')

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('auth/logout/', LogoutView.as_view(), name='logout'),
    path('users/me/', MeView.as_view(), name='me'),
    path('mock/documents/', MockDocumentsView.as_view(), name='mock-documents'),
    path('mock/documents/create/', MockDocumentsCreateView.as_view(), name='mock-documents-create'),
    path('mock/reports/', MockReportsView.as_view(), name='mock-reports'),
    path('admin/', include(router.urls)),
]