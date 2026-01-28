from django.shortcuts import render, redirect

from django.views import View

from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from .models import UserSpecifications

from .forms import ViewRegisterUserForm, ViewLoginUserForm, UserProfileForm



class ViewRegisterUser(View):
    
    template_name = 'account/register.html'
    form_class = ViewRegisterUserForm

    def get(self, request):
        form = self.form_class
        return render(request, self.template_name, {'form': form})
    
    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = User.objects.create_user(cd['username'], cd['email'], cd['password1'])
            if user:
                messages.success(request, f'{user.username} created successfully!', 'success')
                model = authenticate(request, username = cd['username'], password = cd['password1'])
                if model is not None:
                    login(request, model)
                return redirect('home:home')
            return redirect('home:home')
        return render(request, self.template_name, {'form': form})
    


class ViewLoginUser(View):

    template_name = 'account/login.html'
    form_class = ViewLoginUserForm

    def get(self, request):
        form = self.form_class
        return render(request, self.template_name, {'form': form})
    
    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(request, username = cd['username'], password = cd['password'])
            if user is not None:
                login(request, user)
                messages.success(request, f'{user.username} login was successfull!', 'success')
                return redirect('home:home')
        return render(request, self.template_name, {'form': form})
    


class ViewLogoutUser(View):
    def get(self, request):
        logout(request)
        messages.success(request, f'{request.user.username} logout was successfull!')
        return redirect('home:home')
    
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('home:home')
        return super().dispatch(request, *args, **kwargs)
    

class ViewProfileUser(View):

    form_class = UserProfileForm
    template_name = 'account/profile.html'

    def get(self, request):
        form = self.form_class
        return render(request, self.template_name, {'form': form})
    
    def post(self, request):
        user = User.objects.get(pk=request.user.id)
        form = self.form_class(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('home:home')
        return render(request, self.template_name, {'form': form})