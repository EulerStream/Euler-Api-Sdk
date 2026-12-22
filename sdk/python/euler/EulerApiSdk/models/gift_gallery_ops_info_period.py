from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GiftGalleryOpsInfoPeriod")


@_attrs_define
class GiftGalleryOpsInfoPeriod:
    """Unix seconds; both 0 when there is no campaign.

    Attributes:
        starts_at_s (float):
        ends_at_s (float):
    """

    starts_at_s: float
    ends_at_s: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        starts_at_s = self.starts_at_s

        ends_at_s = self.ends_at_s

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "starts_at_s": starts_at_s,
                "ends_at_s": ends_at_s,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        starts_at_s = d.pop("starts_at_s")

        ends_at_s = d.pop("ends_at_s")

        gift_gallery_ops_info_period = cls(
            starts_at_s=starts_at_s,
            ends_at_s=ends_at_s,
        )

        gift_gallery_ops_info_period.additional_properties = d
        return gift_gallery_ops_info_period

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
