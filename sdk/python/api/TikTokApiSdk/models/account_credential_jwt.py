from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.account_credential_jwt_allowed_channels_type_0 import AccountCredentialJwtAllowedChannelsType0


T = TypeVar("T", bound="AccountCredentialJwt")


@_attrs_define
class AccountCredentialJwt:
    """
    Attributes:
        id (str):
        name (None | str):
        max_websockets (float): The connections this JWT may hold at once; 0 when it may open none.
        allowed_channels (AccountCredentialJwtAllowedChannelsType0 | None): The channels this JWT may connect to, with
            every platform (tiktok, twitch, kick, youtube, shopee, whatnot, ebay) present: a list of channels, null for any
            channel, or [] for none. Null when it may connect to any channel on any platform.
        has_session (bool): Whether the JWT carries a TikTok session or an OAuth token. The session itself is never
            returned.
    """

    id: str
    name: None | str
    max_websockets: float
    allowed_channels: AccountCredentialJwtAllowedChannelsType0 | None
    has_session: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.account_credential_jwt_allowed_channels_type_0 import (
            AccountCredentialJwtAllowedChannelsType0,  # noqa: PLC0415
        )

        id = self.id

        name: None | str
        name = self.name

        max_websockets = self.max_websockets

        allowed_channels: dict[str, Any] | None
        if isinstance(self.allowed_channels, AccountCredentialJwtAllowedChannelsType0):
            allowed_channels = self.allowed_channels.to_dict()
        else:
            allowed_channels = self.allowed_channels

        has_session = self.has_session

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "max_websockets": max_websockets,
                "allowed_channels": allowed_channels,
                "has_session": has_session,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_credential_jwt_allowed_channels_type_0 import (
            AccountCredentialJwtAllowedChannelsType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        max_websockets = d.pop("max_websockets")

        def _parse_allowed_channels(data: object) -> AccountCredentialJwtAllowedChannelsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                allowed_channels_type_0 = AccountCredentialJwtAllowedChannelsType0.from_dict(data)

                return allowed_channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AccountCredentialJwtAllowedChannelsType0 | None, data)

        allowed_channels = _parse_allowed_channels(d.pop("allowed_channels"))

        has_session = d.pop("has_session")

        account_credential_jwt = cls(
            id=id,
            name=name,
            max_websockets=max_websockets,
            allowed_channels=allowed_channels,
            has_session=has_session,
        )

        account_credential_jwt.additional_properties = d
        return account_credential_jwt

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
