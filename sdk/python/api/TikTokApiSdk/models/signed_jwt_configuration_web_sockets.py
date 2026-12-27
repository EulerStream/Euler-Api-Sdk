from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.signed_jwt_configuration_web_socket_data import SignedJWTConfigurationWebSocketData


T = TypeVar("T", bound="SignedJWTConfigurationWebSockets")


@_attrs_define
class SignedJWTConfigurationWebSockets:
    """
    Attributes:
        enabled (bool):
        config (SignedJWTConfigurationWebSocketData):
    """

    enabled: bool
    config: SignedJWTConfigurationWebSocketData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        config = self.config.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "config": config,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.signed_jwt_configuration_web_socket_data import (
            SignedJWTConfigurationWebSocketData,  # noqa: PLC0415
        )

        d = dict(src_dict)
        enabled = d.pop("enabled")

        config = SignedJWTConfigurationWebSocketData.from_dict(d.pop("config"))

        signed_jwt_configuration_web_sockets = cls(
            enabled=enabled,
            config=config,
        )

        signed_jwt_configuration_web_sockets.additional_properties = d
        return signed_jwt_configuration_web_sockets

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
