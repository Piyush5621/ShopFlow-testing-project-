from django.core.exceptions import PermissionDenied


def require_authenticated(user):
    if not user or not user.is_authenticated:
        raise PermissionDenied("Login required.")
    return True


def can_view_order(user, order):
    require_authenticated(user)
    return user.is_superuser or order.customer_id == user.id


def require_order_owner(user, order):
    if not can_view_order(user, order):
        raise PermissionDenied("You cannot view this order.")
    return True
