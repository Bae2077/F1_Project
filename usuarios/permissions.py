
from rest_framework.permissions import BasePermission


class EsAdministradorOUsuario(BasePermission):

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        es_admin = request.user.groups.filter(
            name='Administrador'
        ).exists()

        es_administrativo = request.user.groups.filter(
            name='Administrativo'
        ).exists()

        if es_admin:
            return True

        if es_administrativo:
            return request.method in ['GET', 'HEAD', 'OPTIONS']

        return False

    def has_object_permission(self, request, view, obj):
        return self.has_permission(request, view)
