from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.signed_jwt_configuration_api import SignedJWTConfigurationApi
    from ..models.signed_jwt_configuration_cdn import SignedJWTConfigurationCdn
    from ..models.signed_jwt_configuration_metadata import SignedJWTConfigurationMetadata
    from ..models.signed_jwt_configuration_web_sockets import SignedJWTConfigurationWebSockets


T = TypeVar("T", bound="SignedJWTConfiguration")


@_attrs_define
class SignedJWTConfiguration:
    """
    Attributes:
        metadata (SignedJWTConfigurationMetadata):
        api (SignedJWTConfigurationApi):
        websockets (SignedJWTConfigurationWebSockets):
        cdn (SignedJWTConfigurationCdn):
    """

    metadata: SignedJWTConfigurationMetadata
    api: SignedJWTConfigurationApi
    websockets: SignedJWTConfigurationWebSockets
    cdn: SignedJWTConfigurationCdn
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        metadata = self.metadata.to_dict()

        api = self.api.to_dict()

        websockets = self.websockets.to_dict()

        cdn = self.cdn.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "metadata": metadata,
                "api": api,
                "websockets": websockets,
                "cdn": cdn,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.signed_jwt_configuration_api import SignedJWTConfigurationApi  # noqa: PLC0415
        from ..models.signed_jwt_configuration_cdn import SignedJWTConfigurationCdn  # noqa: PLC0415
        from ..models.signed_jwt_configuration_metadata import SignedJWTConfigurationMetadata  # noqa: PLC0415
        from ..models.signed_jwt_configuration_web_sockets import SignedJWTConfigurationWebSockets  # noqa: PLC0415

        d = dict(src_dict)
        metadata = SignedJWTConfigurationMetadata.from_dict(d.pop("metadata"))

        api = SignedJWTConfigurationApi.from_dict(d.pop("api"))

        websockets = SignedJWTConfigurationWebSockets.from_dict(d.pop("websockets"))

        cdn = SignedJWTConfigurationCdn.from_dict(d.pop("cdn"))

        signed_jwt_configuration = cls(
            metadata=metadata,
            api=api,
            websockets=websockets,
            cdn=cdn,
        )

        signed_jwt_configuration.additional_properties = d
        return signed_jwt_configuration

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
