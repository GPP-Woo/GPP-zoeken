from __future__ import annotations

from typing import TYPE_CHECKING, TypeGuard

from django.http import HttpRequest

if TYPE_CHECKING:
    from woo_search.accounts.models import User


class AuthenticatedHttpRequest(HttpRequest):
    user: User  # pyright: ignore[reportIncompatibleVariableOverride]


def is_authenticated_request(
    request: HttpRequest,
) -> TypeGuard[AuthenticatedHttpRequest]:
    return request.user.is_authenticated
