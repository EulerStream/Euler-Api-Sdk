from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.signed_jwt_configuration_metadata_version import SignedJWTConfigurationMetadataVersion
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.signed_jwt_configuration_metadata_extra import SignedJWTConfigurationMetadataExtra


T = TypeVar("T", bound="SignedJWTConfigurationMetadata")


@_attrs_define
class SignedJWTConfigurationMetadata:
    """
    Attributes:
        version (SignedJWTConfigurationMetadataVersion):
        expire_after (float):
        id (str):
        expires_at (float):
        account_id (float):
        api_key_id (float):
        name (str | Unset):
        extra (SignedJWTConfigurationMetadataExtra | Unset):
    """

    version: SignedJWTConfigurationMetadataVersion
    expire_after: float
    id: str
    expires_at: float
    account_id: float
    api_key_id: float
    name: str | Unset = UNSET
    extra: SignedJWTConfigurationMetadataExtra | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version.value

        expire_after = self.expire_after

        id = self.id

        expires_at = self.expires_at

        account_id = self.account_id

        api_key_id = self.api_key_id

        name = self.name

        extra: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extra, Unset):
            extra = self.extra.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "expireAfter": expire_after,
                "id": id,
                "expiresAt": expires_at,
                "accountId": account_id,
                "apiKeyId": api_key_id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if extra is not UNSET:
            field_dict["extra"] = extra

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.signed_jwt_configuration_metadata_extra import (
            SignedJWTConfigurationMetadataExtra,  # noqa: PLC0415
        )

        d = dict(src_dict)
        version = SignedJWTConfigurationMetadataVersion(d.pop("version"))

        expire_after = d.pop("expireAfter")

        id = d.pop("id")

        expires_at = d.pop("expiresAt")

        account_id = d.pop("accountId")

        api_key_id = d.pop("apiKeyId")

        name = d.pop("name", UNSET)

        _extra = d.pop("extra", UNSET)
        extra: SignedJWTConfigurationMetadataExtra | Unset
        if isinstance(_extra, Unset):
            extra = UNSET
        else:
            extra = SignedJWTConfigurationMetadataExtra.from_dict(_extra)

        signed_jwt_configuration_metadata = cls(
            version=version,
            expire_after=expire_after,
            id=id,
            expires_at=expires_at,
            account_id=account_id,
            api_key_id=api_key_id,
            name=name,
            extra=extra,
        )

        signed_jwt_configuration_metadata.additional_properties = d
        return signed_jwt_configuration_metadata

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
