from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.signed_jwt_configuration_web_socket_data_allowed_channels_type_0 import (
        SignedJWTConfigurationWebSocketDataAllowedChannelsType0,
    )


T = TypeVar("T", bound="SignedJWTConfigurationWebSocketData")


@_attrs_define
class SignedJWTConfigurationWebSocketData:
    """
    Attributes:
        allowed_channels (None | SignedJWTConfigurationWebSocketDataAllowedChannelsType0): The channels this JWT may
            connect to, by platform (tiktok, twitch, kick, youtube, shopee, whatnot, ebay): a list of channels, null for any
            channel, or [] for none. A platform the map leaves out is denied. Omitted, null or {} allows every channel on
            every platform.
        max_web_sockets (float):
        encrypted_o_auth_token (str | Unset):
        encrypted_tt_target_idc (str | Unset):
        encrypted_session_id (str | Unset):
    """

    allowed_channels: None | SignedJWTConfigurationWebSocketDataAllowedChannelsType0
    max_web_sockets: float
    encrypted_o_auth_token: str | Unset = UNSET
    encrypted_tt_target_idc: str | Unset = UNSET
    encrypted_session_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.signed_jwt_configuration_web_socket_data_allowed_channels_type_0 import (
            SignedJWTConfigurationWebSocketDataAllowedChannelsType0,  # noqa: PLC0415
        )

        allowed_channels: dict[str, Any] | None
        if isinstance(self.allowed_channels, SignedJWTConfigurationWebSocketDataAllowedChannelsType0):
            allowed_channels = self.allowed_channels.to_dict()
        else:
            allowed_channels = self.allowed_channels

        max_web_sockets = self.max_web_sockets

        encrypted_o_auth_token = self.encrypted_o_auth_token

        encrypted_tt_target_idc = self.encrypted_tt_target_idc

        encrypted_session_id = self.encrypted_session_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allowedChannels": allowed_channels,
                "maxWebSockets": max_web_sockets,
            }
        )
        if encrypted_o_auth_token is not UNSET:
            field_dict["encryptedOAuthToken"] = encrypted_o_auth_token
        if encrypted_tt_target_idc is not UNSET:
            field_dict["encryptedTtTargetIdc"] = encrypted_tt_target_idc
        if encrypted_session_id is not UNSET:
            field_dict["encryptedSessionId"] = encrypted_session_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.signed_jwt_configuration_web_socket_data_allowed_channels_type_0 import (
            SignedJWTConfigurationWebSocketDataAllowedChannelsType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_allowed_channels(data: object) -> None | SignedJWTConfigurationWebSocketDataAllowedChannelsType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                allowed_channels_type_0 = SignedJWTConfigurationWebSocketDataAllowedChannelsType0.from_dict(data)

                return allowed_channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SignedJWTConfigurationWebSocketDataAllowedChannelsType0, data)

        allowed_channels = _parse_allowed_channels(d.pop("allowedChannels"))

        max_web_sockets = d.pop("maxWebSockets")

        encrypted_o_auth_token = d.pop("encryptedOAuthToken", UNSET)

        encrypted_tt_target_idc = d.pop("encryptedTtTargetIdc", UNSET)

        encrypted_session_id = d.pop("encryptedSessionId", UNSET)

        signed_jwt_configuration_web_socket_data = cls(
            allowed_channels=allowed_channels,
            max_web_sockets=max_web_sockets,
            encrypted_o_auth_token=encrypted_o_auth_token,
            encrypted_tt_target_idc=encrypted_tt_target_idc,
            encrypted_session_id=encrypted_session_id,
        )

        signed_jwt_configuration_web_socket_data.additional_properties = d
        return signed_jwt_configuration_web_socket_data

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
