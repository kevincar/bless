import os

from typing import Optional

from dbus_next.auth import AuthExternal, Authenticator # type: ignore


class BlessAuthExternalBlueZDBus(AuthExternal):
    """EXTERNAL D-Bus authentication with a configurable UID."""

    def __init__(self, uid: int):
        super().__init__()
        self.uid = uid

    def _authentication_start(self, negotiate_unix_fd=False) -> str:
        self.negotiate_unix_fd = negotiate_unix_fd
        hex_uid = str(self.uid).encode("ascii").hex()
        return f"AUTH EXTERNAL {hex_uid}"

    @staticmethod
    def from_environment() -> Authenticator:
        """Create an authenticator from BLESS_DBUS_AUTH_UID."""
        auth_uid = os.environ.get("BLESS_DBUS_AUTH_UID")

        if auth_uid is None:
            return AuthExternal()

        if not auth_uid.isascii() or not auth_uid.isdecimal():
            raise ValueError(
                "BLESS_DBUS_AUTH_UID must be a non-negative integer"
            )

        return BlessAuthExternalBlueZDBus(int(auth_uid))
