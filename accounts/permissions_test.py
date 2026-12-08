from django.contrib.auth.models import AnonymousUser
from django.core.exceptions import PermissionDenied
from django.test import SimpleTestCase

from accounts.permissions import require_authenticated


class PermissionHelperTests(SimpleTestCase):
    def test_anonymous_user_is_rejected(self):
        with self.assertRaises(PermissionDenied):
            require_authenticated(AnonymousUser())
