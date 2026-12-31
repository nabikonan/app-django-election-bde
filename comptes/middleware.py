from django.shortcuts import redirect
from django.urls import reverse


class ChangementMotDePasseMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if (
            request.user.is_authenticated
            and request.user.doit_changer_mdp
        ):

            chemins_autorises = [
                reverse('comptes:changer_mdp'),
                reverse('comptes:deconnexion'),
            ]

            if request.path_info not in chemins_autorises:
                return redirect('comptes:changer_mdp')

        return self.get_response(request)