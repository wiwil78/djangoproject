from django.shortcuts import render
from .models import VersetDuJour
from datetime import date
from django.shortcuts import render, get_object_or_404



#def home(request):
 #   verset = VersetDuJour.objects.filter(date=date.today()).first()
 #   return render(request, 'dailyverse/home.html', {
 #       'verset': verset
 #   })

from django.shortcuts import render
from django.utils import timezone
from .models import VersetDuJour, Theme

from django.utils import timezone
from .models import Theme, VersetDuJour

from dailyverse.models import VersetDuJour, Theme
from django.utils import timezone

from django.shortcuts import render
from django.utils import timezone
from .models import VersetDuJour, Theme


def home(request):
    today = timezone.now().date()

    # ==============================
    # VERSET DU JOUR
    # ==============================
    verset = VersetDuJour.objects.filter(date=today).first()

    # ==============================
    # THEME DE LA SEMAINE
    # (basé sur date_debut)
    # ==============================
    theme_semaine = (
        Theme.objects
        .filter(date_debut__lte=today)
        .order_by('-date_debut')
        .first()
    )

    # ==============================
    # CAROUSEL DE VERSETS (HOME TOP)
    # ==============================
    carousel_versets = (
        VersetDuJour.objects
        .order_by('-date')[:5]
    )

    # ==============================
    # 📚 EXPLORER PAR INTÉRÊT
    # (UX guidé, PAS besoin de model)
    # ==============================
    explorer_interets = [
        "Foi",
        "Prière",
        "Relèvement",
        "Espérance",
        "Guérison",
        "Patience",
        "Direction divine",

        
    ]

    # ==============================
    # 🎧 DERNIÈRES MÉDITATIONS AUDIO
    # ==============================
    dernieres_meditations = (
        VersetDuJour.objects
        .filter(audio__isnull=False)
        .exclude(audio="")
        .order_by('-date')[:3]
    )

    # ==============================
    # CONTEXT FINAL
    # ==============================
    context = {
        "verset": verset,
        "theme_semaine": theme_semaine,
        "carousel_versets": carousel_versets,
        "explorer_interets": explorer_interets,
        "dernieres_meditations": dernieres_meditations,
    }

    return render(request, "dailyverse/home.html", context)



from django.db.models import Q

def search(request):
    query = request.GET.get('q')
    results = []
    if query:
        results = VersetDuJour.objects.filter(
            Q(reference__icontains=query) |
            Q(verset__icontains=query) |
            Q(meditation__icontains=query)
        ).order_by('-date')
    return render(request, 'dailyverse/search.html', {'results': results, 'query': query})

from django.shortcuts import render
from django.core.mail import send_mail

def contact(request):
    if request.method == "POST":
        nom = request.POST.get("nom")
        email = request.POST.get("email")
        message = request.POST.get("message")

        # Ou ka voye imèl la si ou vle
        # send_mail(
        #     f"Message de {nom}",
        #     message,
        #     email,
        #     ['contact@wnministries.org'],
        #     fail_silently=False,
        # )

        return render(request, "dailyverse/contact_thanks.html", {"nom": nom})

    return render(request, "dailyverse/contact.html")



# dailyverse/views.py
from django.shortcuts import render, redirect
from .models import PrayerRequest

def prayer(request):
    if request.method == "POST":
        name = request.POST.get("name", "Anonyme")
        email = request.POST.get("email", "")
        message = request.POST.get("message", "")
        anonymous = request.POST.get("anonymous") == "on"

        if message.strip():  # Verifye ke yo ekri yon mesaj
            PrayerRequest.objects.create(
                name=name if not anonymous else "Anonyme",
                email=email,
                message=message,
                anonymous=anonymous
            )
            return render(request, "dailyverse/prayer_thanks.html")  # paj "Merci"
        else:
            error = "Veuillez écrire votre demande de prière."
            return render(request, "dailyverse/prayer.html", {"error": error})
    
    return render(request, "dailyverse/prayer.html")



from .models import Theme

def themes_list(request):
    themes = Theme.objects.order_by('-date_debut')
    return render(request, 'dailyverse/themes.html', {
        'themes': themes
    })

from django.shortcuts import render, get_object_or_404
from .models import Theme

def theme_detail(request, slug):
    theme = get_object_or_404(Theme, slug=slug)

    # ✅ BON RELATION AN
    meditations = theme.versets.all().order_by('date')

    return render(request, 'dailyverse/theme_detail.html', {
        'theme': theme,
        'meditations': meditations
    })

