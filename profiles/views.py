from django.shortcuts import render, redirect
from .models import ProfileItem

def profile_form(request):
    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'add':
            label = request.POST.get('label')
            value = request.POST.get('value')
            if label and value:
                ProfileItem.objects.create(
                    label=label,
                    value=value,
                    order=ProfileItem.objects.count()
                )

        elif action and action.startswith('delete_'):
            item_id = action.split('_')[1]
            ProfileItem.objects.filter(id=item_id).delete()

        elif action == 'save':
            items = ProfileItem.objects.all()
            for item in items:
                new_value = request.POST.get(f'value_{item.id}')
                if new_value:
                    item.value = new_value
                    item.save()

        return redirect('profile_form')

    items = ProfileItem.objects.all().order_by('order')
    return render(request, 'profiles/profile_form.html', {'items': items})