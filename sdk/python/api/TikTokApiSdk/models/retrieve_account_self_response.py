from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_credential import AccountCredential
    from ..models.account_with_permissions_safe import AccountWithPermissionsSafe


T = TypeVar("T", bound="RetrieveAccountSelfResponse")


@_attrs_define
class RetrieveAccountSelfResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        account (AccountWithPermissionsSafe | Unset):
        credential (AccountCredential | Unset):
    """

    code: float
    message: str | Unset = UNSET
    account: AccountWithPermissionsSafe | Unset = UNSET
    credential: AccountCredential | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account, Unset):
            account = self.account.to_dict()

        credential: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credential, Unset):
            credential = self.credential.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if account is not UNSET:
            field_dict["account"] = account
        if credential is not UNSET:
            field_dict["credential"] = credential

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_credential import AccountCredential  # noqa: PLC0415
        from ..models.account_with_permissions_safe import AccountWithPermissionsSafe  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        _account = d.pop("account", UNSET)
        account: AccountWithPermissionsSafe | Unset
        if isinstance(_account, Unset):
            account = UNSET
        else:
            account = AccountWithPermissionsSafe.from_dict(_account)

        _credential = d.pop("credential", UNSET)
        credential: AccountCredential | Unset
        if isinstance(_credential, Unset):
            credential = UNSET
        else:
            credential = AccountCredential.from_dict(_credential)

        retrieve_account_self_response = cls(
            code=code,
            message=message,
            account=account,
            credential=credential,
        )

        retrieve_account_self_response.additional_properties = d
        return retrieve_account_self_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
