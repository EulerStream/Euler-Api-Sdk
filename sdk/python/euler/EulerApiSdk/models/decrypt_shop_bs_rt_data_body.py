from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DecryptShopBsRtDataBody")


@_attrs_define
class DecryptShopBsRtDataBody:
    """
    Attributes:
        data (str): The base64 `data` field from a TikTok Shop bs-rt request.
        random (int): The original request's unsigned 32-bit random value.
        timestamp (int): The original request timestamp in milliseconds.
        page_path (str): The exact page path used by the original request's key derivation.
        sdk_version (str): The SDK version used by the original request's key derivation.
    """

    data: str
    random: int
    timestamp: int
    page_path: str
    sdk_version: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = self.data

        random = self.random

        timestamp = self.timestamp

        page_path = self.page_path

        sdk_version = self.sdk_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
                "random": random,
                "timestamp": timestamp,
                "pagePath": page_path,
                "sdkVersion": sdk_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        data = d.pop("data")

        random = d.pop("random")

        timestamp = d.pop("timestamp")

        page_path = d.pop("pagePath")

        sdk_version = d.pop("sdkVersion")

        decrypt_shop_bs_rt_data_body = cls(
            data=data,
            random=random,
            timestamp=timestamp,
            page_path=page_path,
            sdk_version=sdk_version,
        )

        decrypt_shop_bs_rt_data_body.additional_properties = d
        return decrypt_shop_bs_rt_data_body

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
