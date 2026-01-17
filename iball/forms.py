from django import forms
from django.core.validators import RegexValidator
from iball.models import UserRegistration

postal_validator=RegexValidator(regex=r"^\d{6}$",message="Kindly eneter 6 digits only ")

contact_validator=RegexValidator(regex=r"^\d{10}$",message="Kindly enter 10 digits only ")

class UserRegistrationForm(forms.Form):
    username=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    firstname=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    lastname=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    email=forms.EmailField(widget=forms.EmailInput(attrs={'class':'form-control'}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))
    confirm_password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))
    city=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    address=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    postal_code=forms.CharField(validators=[postal_validator],widget=forms.NumberInput(attrs={'class':'form-control'}))
    contact=forms.CharField(validators=[contact_validator],widget=forms.NumberInput(attrs={'class':'form-control'}))


    def clean(self):
        data=self.cleaned_data
        password=data.get('password')
        confirm_password=data.get('confirm_password')

        if password != confirm_password:
            raise forms.ValidationError("Password MissMatch")
        
        return data
    
    def save(self):
        user=UserRegistration.objects.create_user(
            username=self.cleaned_data['username'],
            first_name=self.cleaned_data['firstname'],
            last_name=self.cleaned_data['lastname'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password'],
            city=self.cleaned_data['city'],
            address=self.cleaned_data['address'],
            postal_code=self.cleaned_data['postal_code'],
            contact=self.cleaned_data['contact']
        )
        return user
    

class UserLoginForm(forms.Form):
    username=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))