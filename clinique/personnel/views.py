from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect

from .models import (
    Medecin,
    Infirmier,
    Laborantin,
    AgentAdministratif,
    Receptionniste,
)


ROLES = {
    "medecin": {"label": "Médecin", "model": Medecin, "dashboard": "dashboard_medecin"},
    "infirmier": {"label": "Infirmier", "model": Infirmier, "dashboard": "dashboard_infirmier"},
    "laborantin": {"label": "Laborantin", "model": Laborantin, "dashboard": "dashboard_laborantin"},
    "administratif": {"label": "Agent Administratif", "model": AgentAdministratif, "dashboard": "dashboard_administratif"},
    "receptionniste": {"label": "Réceptionniste", "model": Receptionniste, "dashboard": "dashboard_receptionniste"},
}

def _get_role(user):
    if not user.is_authenticated:
        return None
    for role, config in ROLES.items():
        if config["model"].objects.filter(user=user).exists():
            return role
    return None

def accueil(request):
    return render(request, 'personnel/accueil.html', {"roles": ROLES})

def login_role(request, role):
    if role not in ROLES:
        return HttpResponseForbidden("Rôle inconnu.")
    
    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            # Vérifier que l'user appartient bien à ce rôle
            model = ROLES[role]["model"]
            if model.objects.filter(user=user).exists():
                login(request, user)
                return redirect(ROLES[role]["dashboard"])
            else:
                error = f"Ce compte n'est pas un {ROLES[role]['label']}."
        else:
            error = "Nom d'utilisateur ou mot de passe incorrect."
    
    return render(request, 'personnel/login_role.html', {
        "role": role,
        "label": ROLES[role]["label"],
        "error": error,
    })

def deconnexion(request):
    logout(request)
    return redirect('accueil')

@login_required(login_url="/")
def dashboard_medecin(request):
    if _get_role(request.user) != "medecin":
        return HttpResponseForbidden("Accès refusé.")
    objet = Medecin.objects.get(user=request.user)
    return render(request, "personnel/dashboard.html", {"role": "Médecin", "objet": objet})

@login_required(login_url="/")
def dashboard_infirmier(request):
    if _get_role(request.user) != "infirmier":
        return HttpResponseForbidden("Accès refusé.")
    objet = Infirmier.objects.get(user=request.user)
    return render(request, "personnel/dashboard.html", {"role": "Infirmier", "objet": objet})

@login_required(login_url="/")
def dashboard_laborantin(request):
    if _get_role(request.user) != "laborantin":
        return HttpResponseForbidden("Accès refusé.")
    objet = Laborantin.objects.get(user=request.user)
    return render(request, "personnel/dashboard.html", {"role": "Laborantin", "objet": objet})

@login_required(login_url="/")
def dashboard_administratif(request):
    if _get_role(request.user) != "administratif":
        return HttpResponseForbidden("Accès refusé.")
    objet = AgentAdministratif.objects.get(user=request.user)
    return render(request, "personnel/dashboard.html", {"role": "Agent Administratif", "objet": objet})

@login_required(login_url="/")
def dashboard_receptionniste(request):
    if _get_role(request.user) != "receptionniste":
        return HttpResponseForbidden("Accès refusé.")
    objet = Receptionniste.objects.get(user=request.user)
    return render(request, "personnel/dashboard.html", {"role": "Réceptionniste", "objet": objet})