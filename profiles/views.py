from django.shortcuts import render, redirect
from .models import Profile

def profile_form(request):
    profile = Profile.objects.first()
    
    if request.method == 'POST':
        data = request.POST
        if profile:
            profile.nickname = data['nickname']
            profile.favorite_color = data['favorite_color']
            profile.favorite_food = data['favorite_food']
            profile.favorite_animal = data['favorite_animal']
            profile.favorite_place = data['favorite_place']
            profile.favorite_number = data['favorite_number']
            profile.hobby = data['hobby']
            profile.save()
        else:
            Profile.objects.create(
                nickname=data['nickname'],
                favorite_color=data['favorite_color'],
                favorite_food=data['favorite_food'],
                favorite_animal=data['favorite_animal'],
                favorite_place=data['favorite_place'],
                favorite_number=data['favorite_number'],
                hobby=data['hobby'],
            )
        return redirect('profile_form')

    return render(request, 'profiles/profile_form.html', {'profile': profile})