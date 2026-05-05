from rest_framework import serializers  # serializers convert complex data like models into JSON that React can read
from .models import User  # import our custom User model from the same app

# RegisterSerializer handles NEW user registration (signing up)
class RegisterSerializer(serializers.ModelSerializer):
    
    # write_only=True means password is accepted coming IN but never sent back OUT in a response
    # this is a security rule - never expose passwords in API responses
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User  # which model this serializer is based on
        fields = ['username', 'email', 'password', 'role']  # only these fields are accepted in the request

    # this method runs automatically when we call serializer.save()
    # it takes the cleaned validated data and creates a real user in the database
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),  # .get() means use empty string if email was not provided
            password=validated_data['password'],  # create_user automatically hashes this - never stored as plain text
            role=validated_data.get('role', 'veteran')  # default role is veteran if none was provided
        )
        return user  # return the newly created user object


# UserSerializer handles READING user data (after login or profile requests)
# it does not handle passwords at all - only safe info to send back to React
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role']  # these 4 fields are safe to send back to React