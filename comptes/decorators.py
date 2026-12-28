from functools import wraps
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .models import Utilisateur


def admin_required(view_func):

    @wraps(view_func)
    @login_required(login_url='comptes:connexion')
    def wrapper(request, *args, **kwargs):
        if request.user.role != Utilisateur.Role.ADMIN:
            raise PermissionDenied
        return view_func(request, *args, **kwargs)

    return wrapper