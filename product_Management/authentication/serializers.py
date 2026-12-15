from django.contrib.auth.models import User

from django.contrib.auth.password_validation import validate_password

from rest_framework import serializers

from rest_framework.validators import UniqueValidator


class UserRegistrationSerializer(serializers.ModelSerializer):

    email = serializers.EmailField(

        required=True,

        validators=[UniqueValidator(queryset=User.objects.all())],
    )

    password = serializers.CharField(write_only=True, trim_whitespace=False)

    class Meta:

        model = User

        fields = ('id', 'username', 'email', 'password')

        extra_kwargs = {

            'username': {

                'validators': [UniqueValidator(queryset=User.objects.all())],
            },
        }

    def validate_password(self, value):

        validate_password(value)

        return value

    def create(self, validated_data):

        return User.objects.create_user(

            username=validated_data['username'],

            email=validated_data['email'],


            password=validated_data['password'],
            
        )
    
