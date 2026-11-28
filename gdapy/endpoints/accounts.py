from random import randint
from typing import TYPE_CHECKING, Annotated

from .. import utils
from ..enums import Salts, Secrets
from .gd_responses import AccountSettings, SyncAccountResponse

"""
UNIMPLEMENTED: update_acount_settings
"""

if TYPE_CHECKING:
    from ..client import GDClient


class AccountsEndpoints:
    def __init__(self, client: "GDClient"):
        self.client: GDClient = client

    def backup_account_new(self, save_data: str) -> None:
        """Saves account data. UNTESTED!!

        Args:
            save_data (str): The save data for CCGameManager.dat and CCLocalLevels.dat, both compressed with gzip and separated by a semicolon `;`
        """
        print(
            "WARNING: This endpoint (update_account_settings) is untested! It may work, but it also may not! Bewarned..."
        )

        self.client.check_logged_in()

        self.client.gd_post(
            "accounts/backupGJAccountNew.php",
            {"saveData": save_data},
            Secrets.ACCOUNT,
        )

    def login_account(
        self, udid: str, user_name: str, gjp2: str, steam_id: str = ""
    ) -> tuple[int, int]:
        """Endpoint used to log in to a player's Geometry Dash account. You might want to use log_in() instead.

        Returns:
            tuple[account_id, user_id]
        """

        data = {"udid": udid, "userName": user_name, "gjp2": gjp2}

        if steam_id:
            data["sID"] = steam_id

        response = self.client.gd_post("accounts/loginGJAccount", data, Secrets.ACCOUNT)

        account_id, user_id = map(int, response.split(","))

        return (account_id, user_id)

    def log_in(
        self, username: str, password: str, udid: str = ""
    ) -> int:
        """Logs in using a given username and password, and saves credentials for further use.

        Returns:
            user_id
        """

        if not udid:  # truly amazing udid implementation rob
            udid = "NoUDID_" + str(randint(0, 1000000000))

        gjp2 = utils.gd_sha1(password, Salts.GJP2)

        response = self.login_account(udid, username, gjp2)

        account_id, user_id = response

        self.client.saved_data |= {
            "userName": username.lower(),
            "uuid": account_id,
            "udid": udid,
            "userID": user_id,
        }

        self.client.common_data |= {
            "accountID": account_id,
            "gjp2": gjp2,
        }

        self.client.logged_in = True

        return user_id

    def log_out(self) -> None:
        """Logs out. Deletes all login information from extra_data and saved_data."""
        self.client.check_logged_in()

        for parameter in ("accountID", "gjp2"):
            self.client.common_data.pop(parameter)

        for parameter in ("userName", "uuid", "udid"):
            self.client.saved_data.pop(parameter)

        self.client.logged_in = False

    def register_account(self, username: str, password: str, email: str):
        """NOT IMPLEMENTED; replaced in 2.2 with register.php according to gddocs. Does this still work, or is it obsolete?"""
        raise NotImplementedError()

    def sync_account_new(self) -> SyncAccountResponse:
        """Loads account data if logged in

        Returns:
            SyncAccountResponse
        """
        self.client.check_logged_in()

        response = self.client.gd_post(
            "https://www.robtopgames.org/database/accounts/syncGJAccountNew.php",
            {},
            Secrets.ACCOUNT,
        )

        return SyncAccountResponse.from_string(response)

    def update_account_settings(
        self, account_id: int, gjp2: str, settings: AccountSettings
    ):
        """NOT IMPLEMENTED"""
        raise NotImplementedError()
