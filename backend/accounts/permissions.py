from rest_framework.permissions import BasePermission

class HasStaffRole(BasePermission):
    allowed_roles = set()

    def has_permission(self, request, view):
        user = request.user
        return bool(
            user and user.is_authenticated and
            (user.is_superuser or user.role in self.allowed_roles)
        )

class IsSupportOrManager(HasStaffRole):
    allowed_roles = {"support", "manager"}

class IsTechnicianOrManager(HasStaffRole):
    allowed_roles = {"technician", "manager"}

class IsInventoryOrManager(HasStaffRole):
    allowed_roles = {"inventory", "manager"}

class IsFinanceOrManager(HasStaffRole):
    allowed_roles = {"finance", "manager"}
