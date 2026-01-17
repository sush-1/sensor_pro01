from rest_framework import serializers
from django.core.validators import RegexValidator
from iball.models import UserRegistration
postal_validator=RegexValidator(regex=r"^\d{6}$",message="kindly enter 6 digits only")
contact_validator=RegexValidator(regex=r"^\d{10}$",message="kindly enter 10 digits only")

class UserSerializer(serializers.ModelSerializer):
    confirm_password=serializers.CharField(write_only=True)
    postal_code=serializers.CharField(validators=[postal_validator])
    contact=serializers.CharField(validators=[contact_validator])

    class Meta:
        model=UserRegistration
        fields=['username','first_name','last_name','email','password','confirm_password','city','address','postal_code','contact']
        extra_kwargs={'password':{'write_only':True}}

    def validate(self, attrs):
        password=attrs.get('password')
        confirm_password=attrs.get('confirm_password')

        if password != confirm_password:
            raise serializers.ValidationError('password missmatch')
        
        return attrs
    def create(self, validated_data):
        password=validated_data.pop('password')
        validated_data.pop('confirm_password')
        user=UserRegistration(**validated_data)
        user.set_password(password)
        user.save()
        return user

class UserLoginSerializer(serializers.Serializer):
    username=serializers.CharField(max_length=100)
    password=serializers.CharField(max_length=100)