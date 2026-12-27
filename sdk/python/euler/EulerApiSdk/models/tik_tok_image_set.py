from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TikTokImageSet")


@_attrs_define
class TikTokImageSet:
    """
    Attributes:
        thumb (None | str):
        medium (None | str):
        large (None | str):
    """

    thumb: None | str
    medium: None | str
    large: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        thumb: None | str
        thumb = self.thumb

        medium: None | str
        medium = self.medium

        large: None | str
        large = self.large

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "thumb": thumb,
                "medium": medium,
                "large": large,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_thumb(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        thumb = _parse_thumb(d.pop("thumb"))

        def _parse_medium(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        medium = _parse_medium(d.pop("medium"))

        def _parse_large(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        large = _parse_large(d.pop("large"))

        tik_tok_image_set = cls(
            thumb=thumb,
            medium=medium,
            large=large,
        )

        tik_tok_image_set.additional_properties = d
        return tik_tok_image_set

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
