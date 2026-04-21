from django.db import models
from django.contrib.auth.models import User

class Livre(models.Model):
    titre = models.CharField(max_length=100)
    auteur = models.CharField(max_length=100)
    resume = models.TextField()
    quantite = models.IntegerField()
    date_ajout = models.DateTimeField(auto_now_add=True)

    proprietaire = models.ForeignKey(User, on_delete=models.CASCADE)

    def str(self):
        return self.titre