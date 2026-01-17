from django.shortcuts import render
from django.views.generic import FormView,TemplateView
from iball.forms import UserRegistrationForm,UserLoginForm
from django.contrib.auth import authenticate,login
from django.urls import reverse_lazy
from django.contrib import messages
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from iball.serializers import UserSerializer,UserLoginSerializer
# Create your views here.

class HomeView(TemplateView):
    template_name='index.html'


class UserRegistrationView(FormView):
    form_class=UserRegistrationForm
    template_name="signup.html"
    success_url=reverse_lazy('login')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

class UserLoginView(FormView):
    form_class=UserLoginForm
    template_name='login.html'
    success_url=reverse_lazy('home')

    def form_valid(self, form):
        username=form.cleaned_data['username']
        password=form.cleaned_data['password']

        user=authenticate(request=self.request,username=username,password=password) 
        if user is not None:
            login(self.request,user=user)
            messages.success(self.request,"User Login Successfully")
            return super().form_valid(form)
        form.add_error(None,"User Unauthorised")
        return super().form_invalid(form)
    
class UserRegistrationApiView(APIView):
    def post(self,request,*args,**kwargs):
        serializer=UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg":'User Created Sucessfully'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

class UserLoginApiView(APIView):
    def post(self,request,*args,**kwargs):
        serializer=UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            username=serializer.validated_data['username']
            password=serializer.validated_data['password']
            
            user=authenticate(request=self.request,username=username,password=password)

            if user is not None:
                login(self.request,user=user)
                return Response({'msg':"user Login Succeessfullt"},status=status.HTTP_200_OK)
            return Response({"detail":"Invalid username or password "},status=status.HTTP_401_UNAUTHORIZED)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

