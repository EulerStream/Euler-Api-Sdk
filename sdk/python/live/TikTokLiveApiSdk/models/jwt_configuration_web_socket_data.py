from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jwt_configuration_web_socket_data_allowed_channels_type_0 import (
        JWTConfigurationWebSocketDataAllowedChannelsType0,
    )


T = TypeVar("T", bound="JWTConfigurationWebSocketData")


@_attrs_define
class JWTConfigurationWebSocketData:
    """
    Attributes:
        max_web_sockets (float):
        oauth_token (str | Unset):
        tt_target_idc (str | Unset):
        session_id (str | Unset):
        allowed_channels (JWTConfigurationWebSocketDataAllowedChannelsType0 | None | Unset): The channels this JWT may
            connect to, by platform (tiktok, twitch, kick, youtube, shopee, whatnot, ebay): a list of channels, null for any
            channel, or [] for none. A platform the map leaves out is denied. Omitted, null or {} allows every channel on
            every platform.
    """

    max_web_sockets: float
    oauth_token: str | Unset = UNSET
    tt_target_idc: str | Unset = UNSET
    session_id: str | Unset = UNSET
    allowed_channels: JWTConfigurationWebSocketDataAllowedChannelsType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.jwt_configuration_web_socket_data_allowed_channels_type_0 import (
            JWTConfigurationWebSocketDataAllowedChannelsType0,  # noqa: PLC0415
        )

        max_web_sockets = self.max_web_sockets

        oauth_token = self.oauth_token

        tt_target_idc = self.tt_target_idc

        session_id = self.session_id

        allowed_channels: dict[str, Any] | None | Unset
        if isinstance(self.allowed_channels, Unset):
            allowed_channels = UNSET
        elif isinstance(self.allowed_channels, JWTConfigurationWebSocketDataAllowedChannelsType0):
            allowed_channels = self.allowed_channels.to_dict()
        else:
            allowed_channels = self.allowed_channels

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "maxWebSockets": max_web_sockets,
            }
        )
        if oauth_token is not UNSET:
            field_dict["oauthToken"] = oauth_token
        if tt_target_idc is not UNSET:
            field_dict["ttTargetIdc"] = tt_target_idc
        if session_id is not UNSET:
            field_dict["sessionId"] = session_id
        if allowed_channels is not UNSET:
            field_dict["allowedChannels"] = allowed_channels

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.jwt_configuration_web_socket_data_allowed_channels_type_0 import (
            JWTConfigurationWebSocketDataAllowedChannelsType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        max_web_sockets = d.pop("maxWebSockets")

        oauth_token = d.pop("oauthToken", UNSET)

        tt_target_idc = d.pop("ttTargetIdc", UNSET)

        session_id = d.pop("sessionId", UNSET)

        def _parse_allowed_channels(data: object) -> JWTConfigurationWebSocketDataAllowedChannelsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                allowed_channels_type_0 = JWTConfigurationWebSocketDataAllowedChannelsType0.from_dict(data)

                return allowed_channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(JWTConfigurationWebSocketDataAllowedChannelsType0 | None | Unset, data)

        allowed_channels = _parse_allowed_channels(d.pop("allowedChannels", UNSET))

        jwt_configuration_web_socket_data = cls(
            max_web_sockets=max_web_sockets,
            oauth_token=oauth_token,
            tt_target_idc=tt_target_idc,
            session_id=session_id,
            allowed_channels=allowed_channels,
        )

        jwt_configuration_web_socket_data.additional_properties = d
        return jwt_configuration_web_socket_data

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
