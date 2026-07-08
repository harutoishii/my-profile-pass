from django.shortcuts import render, redirect
from profiles.models import ProfileItem
from .models import SavedPassphrase
import random
import pykakasi

def to_romaji(text):
    kks = pykakasi.kakasi()
    result = kks.convert(text)
    romaji = ''.join([item['hepburn'] for item in result])
    romaji = romaji.replace(' ', '')
    romaji = romaji.replace('uu', 'u')
    romaji = romaji.replace('ou', 'o')
    romaji = romaji.replace('oo', 'o')
    romaji = romaji.replace('aa', 'a')
    romaji = romaji.replace('ii', 'i')
    romaji = romaji.replace('ee', 'e')
    return romaji.capitalize()

def generate(request):
    items = ProfileItem.objects.all().order_by('order')
    passphrase = None
    site = ''
    SEPARATORS = ['-', '_', '@', '#']

    if request.method == 'POST':
        action = request.POST.get('action')
        site = request.POST.get('site', '')

        if action == 'save':
            SavedPassphrase.objects.create(
                site_name=site,
                passphrase=request.POST.get('passphrase')
            )
            return redirect('saved_list')

        separator = request.POST.get('separator', '-')
        word_count = int(request.POST.get('word_count', 3))
        selected_ids = request.POST.getlist('fields')

        words = []
        for item in items:
            if str(item.id) in selected_ids:
                words.append(to_romaji(item.value))

        if not words:
            words = [to_romaji(item.value) for item in items]

        random.shuffle(words)
        words = words[:word_count]

        passphrase = separator.join(words)

        if site:
            passphrase += separator + to_romaji(site)[:2].capitalize()

    return render(request, 'generator/generate.html', {
        'passphrase': passphrase,
        'items': items,
        'separators': SEPARATORS,
        'site': site,
    })

def saved_list(request):
    passphrases = SavedPassphrase.objects.all().order_by('-created_at')
    return render(request, 'generator/saved_list.html', {
        'passphrases': passphrases,
    })