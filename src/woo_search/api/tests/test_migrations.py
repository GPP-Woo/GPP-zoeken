from django.test import override_settings

from django_test_migrations.contrib.unittest_case import MigratorTestCase
from rest_framework.exceptions import AuthenticationFailed

from ..authorization import TokenAuthentication
from ..constants import PermissionOptions
from ..models import generate_token, hash_token


class HashTokenMigrationTest(MigratorTestCase):
    migrate_from = ("api", "0003_application_view_token_at")
    migrate_to = ("api", "0004_alter_application_token")

    def prepare(self):
        Application = self.old_state.apps.get_model("api", "application")

        for _ in range(3):
            Application.objects.create(
                permissions=[PermissionOptions.read, PermissionOptions.write]
            )

        tokens = []

        for application in Application.objects.all():
            application.token = generate_token()
            tokens.append(application.token)
            application.save()

        self.tokens = tokens

    @override_settings(LANGUAGE_CODE="en")
    def test_token_auth_still_works_after_migrations(self):
        Application = self.new_state.apps.get_model("api", "application")
        auth = TokenAuthentication()

        # check that database values doesn't pass the API token authentication
        for application in Application.objects.all():
            with self.assertRaisesMessage(AuthenticationFailed, "Invalid token"):
                auth.authenticate_credentials(application.token)

        # check that raw pre-existing tokens pass the token authentication
        for token in self.tokens:
            authenticate = auth.authenticate_credentials(token)
            self.assertTrue(Application.objects.get(pk=authenticate[1].pk))

    def test_0004_alter_application_token(self):
        Application = self.new_state.apps.get_model("api", "application")

        # ``TokenAuthentication`` queries the current model, whose columns this state
        # may lack, so check what it relies on: the stored token is ``hash_token(key)``
        self.assertEqual(
            set(Application.objects.values_list("token", flat=True)),
            {hash_token(token) for token in self.tokens},
        )
