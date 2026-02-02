from django.db import models
from django.utils.timezone import now


class Theme(models.Model):
    titre = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    slug = models.SlugField(unique=True)
    date_debut = models.DateField(default=now)  # <- default automatique

    def __str__(self):
        return self.titre

class VersetDuJour(models.Model):

    theme = models.ForeignKey(
        Theme,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='versets'
    )

    date = models.DateField(unique=True)

    reference = models.CharField(
        max_length=100,
        help_text="Ex: Psaume 23:1"
    )

    verset = models.TextField(
        help_text="Texte biblique du jour"
    )

    meditation = models.TextField(
        help_text="Texte lu dans l'audio"
    )

    def __str__(self):
        return f"{self.reference} - {self.date}"


    audio = models.FileField(
        upload_to="audios/",
        help_text="Fichier audio du verset"
    )

    image = models.ImageField(
        upload_to="images/",
        help_text="Image visuelle du jour"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.reference} - {self.date}"



class PrayerRequest(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)  # opsyonèl
    message = models.TextField()
    anonymous = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.anonymous:
            return f"Prayer from Anonymous - {self.created_at.date()}"
        return f"Prayer from {self.name} - {self.created_at.date()}"



from django.db import models
from django.utils.timezone import now

class Contact(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    date_envoi = models.DateTimeField(default=now)
    lu = models.BooleanField(default=False)  # Pou admin ka make si yo li mesaj la

    def __str__(self):
        return f"{self.nom} - {self.email} ({self.date_envoi.strftime('%d/%m/%Y %H:%M')})"
