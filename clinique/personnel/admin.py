from django.contrib import admin
from .models import Medecin, Infirmier, Laborantin, AgentAdministratif, Receptionniste
from django.contrib.auth.models import User

class PersonnelAdminBase(admin.ModelAdmin):
    def nom_complet(self, obj):
        return f"{obj.nom} {obj.prenom}"
    nom_complet.short_description = "Nom complet"

    def save_model(self, request, obj, form, change):
        if not obj.user:
            username = f"{obj.prenom.lower()}.{obj.nom.lower()}"
            password = obj.mot_de_passe if obj.mot_de_passe else "clinique2025"
            user, created = User.objects.get_or_create(username=username)
            if created:
                user.set_password(password)
                user.save()
            obj.user = user
        super().save_model(request, obj, form, change)

@admin.register(Medecin)
class MedecinAdmin(PersonnelAdminBase):
    list_display = ('nom_complet', 'specialite')

@admin.register(Infirmier)
class InfirmierAdmin(PersonnelAdminBase):
    list_display = ('nom_complet', 'service')

@admin.register(Laborantin)
class LaborantinAdmin(PersonnelAdminBase):
    list_display = ('nom_complet', 'specialite')

@admin.register(AgentAdministratif)
class AgentAdministratifAdmin(PersonnelAdminBase):
    list_display = ('nom_complet', 'service')

@admin.register(Receptionniste)
class ReceptionnisteAdmin(PersonnelAdminBase):
    list_display = ('nom_complet', 'service')