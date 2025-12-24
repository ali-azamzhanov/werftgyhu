from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.response import Response


class ObtainAuthTokenByEmail(ObtainAuthToken):
	def post(self, request, *args, **kwargs):
		data = request.data.copy()
		# Allow clients to send 'email' instead of 'username'
		if 'email' in data and 'username' not in data:
			data['username'] = data['email']

		serializer = self.serializer_class(data=data, context={'request': request})
		serializer.is_valid(raise_exception=True)
		user = serializer.validated_data['user']
		token, _ = Token.objects.get_or_create(user=user)
		return Response({'token': token.key})
