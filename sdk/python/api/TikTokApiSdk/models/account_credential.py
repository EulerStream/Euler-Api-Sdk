from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_credential_type import AccountCredentialType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_credential_jwt import AccountCredentialJwt


T = TypeVar("T", bound="AccountCredential")


@_attrs_define
class AccountCredential:
    """
    Attributes:
        type_ (AccountCredentialType):
        api_key_id (float): The API key that authenticated; for a JWT, the key that created it.
        jwt (AccountCredentialJwt | Unset):
    """

    type_: AccountCredentialType
    api_key_id: float
    jwt: AccountCredentialJwt | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        api_key_id = self.api_key_id

        jwt: dict[str, Any] | Unset = UNSET
        if not isinstance(self.jwt, Unset):
            jwt = self.jwt.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "api_key_id": api_key_id,
            }
        )
        if jwt is not UNSET:
            field_dict["jwt"] = jwt

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_credential_jwt import AccountCredentialJwt  # noqa: PLC0415

        d = dict(src_dict)
        type_ = AccountCredentialType(d.pop("type"))

        api_key_id = d.pop("api_key_id")

        _jwt = d.pop("jwt", UNSET)
        jwt: AccountCredentialJwt | Unset
        if isinstance(_jwt, Unset):
            jwt = UNSET
        else:
            jwt = AccountCredentialJwt.from_dict(_jwt)

        account_credential = cls(
            type_=type_,
            api_key_id=api_key_id,
            jwt=jwt,
        )

        account_credential.additional_properties = d
        return account_credential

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
