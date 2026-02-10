from rest_framework import authentication, exceptions
from .models import SessionToken


class SessionTokenAuthentication(authentication.BaseAuthentication):
    keyword = 'Token'

    def authenticate(self, request):
        auth = authentication.get_authorization_header(request).decode('utf-8')
        if not auth:
            return None
        parts = auth.split()
        if len(parts) != 2 or parts[0] != self.keyword:
            return None
        token_key = parts[1]
        try:
            token = SessionToken.objects.select_related('user').get(key=token_key)
        except SessionToken.DoesNotExist:
            raise exceptions.AuthenticationFailed('Invalid token')
        if not token.is_active:
            raise exceptions.AuthenticationFailed('Token revoked')
        if not token.user.is_active:
            raise exceptions.AuthenticationFailed('User inactive')
        return (token.user, token)