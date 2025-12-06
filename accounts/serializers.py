from rest_framework import serializers
from django.contrib.auth import get_user_model, password_validation
from . models import Profile

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    Role_Choices = [
        ('admin', 'Admin'),
        ('student', 'Student'),
        ('company', 'Company'),
        ('mentor', 'Mentor')
    ]
    email = serializers.EmailField(required = True)
    password = serializers.CharField(required=True, write_only=True)
    confirm_password = serializers.CharField(required=True, write_only=True)
    role = serializers.ChoiceField(required=True, choices=Role_Choices)

    class Meta:
        model = User
        fields = ['firstname', 'lastname', 'email', 'role', 'password', 'confirm_password']

    def validate(self, attrs):
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')
        email = attrs.get('email')
        firstname = attrs.get('firstname')
        lastname = attrs.get('lastname')

        if password != confirm_password:
            raise serializers.ValidationError("Password IS Not Same")
        
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email IS Alreasy Exists")
        
        if not (firstname[0].isalpha() and lastname[0].isalpha()):
            raise serializers.ValidationError("Firstname and Lastname first letter must be alphabetic.")
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')

        user = User.objects.create_user(**validated_data, password=password)
        user.save()
        return user
    

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'


class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    confirm_password = serializers.CharField(required=True)

    def validate(self, data):
        user = self.context['request'].user

        if data['new_password'] != data['new_password']:
            raise serializers.ValidationError("Password IS Not Same")
        return data
    
    def validate_password(self, value):
        password_validation.validate_password(value)
        return value
    