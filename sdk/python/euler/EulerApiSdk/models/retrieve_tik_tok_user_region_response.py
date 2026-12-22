from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.tik_tok_region_group import TikTokRegionGroup
from ..types import UNSET, Unset

T = TypeVar("T", bound="RetrieveTikTokUserRegionResponse")


@_attrs_define
class RetrieveTikTokUserRegionResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        region (None | str | Unset): ISO 3166-1 alpha-2 code of the country most of the user's latest public posts were
            created in. Null for a user with no public posts.
        region_group (None | TikTokRegionGroup | Unset): The part of the world TikTok keeps the account in: the United
            States, Europe, or the rest of the world. Set only when `region` is null.
    """

    code: float
    message: str | Unset = UNSET
    region: None | str | Unset = UNSET
    region_group: None | TikTokRegionGroup | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        region_group: None | str | Unset
        if isinstance(self.region_group, Unset):
            region_group = UNSET
        elif isinstance(self.region_group, TikTokRegionGroup):
            region_group = self.region_group.value
        else:
            region_group = self.region_group

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if region is not UNSET:
            field_dict["region"] = region
        if region_group is not UNSET:
            field_dict["region_group"] = region_group

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        def _parse_region_group(data: object) -> None | TikTokRegionGroup | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                region_group_type_1 = TikTokRegionGroup(data)

                return region_group_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TikTokRegionGroup | Unset, data)

        region_group = _parse_region_group(d.pop("region_group", UNSET))

        retrieve_tik_tok_user_region_response = cls(
            code=code,
            message=message,
            region=region,
            region_group=region_group,
        )

        retrieve_tik_tok_user_region_response.additional_properties = d
        return retrieve_tik_tok_user_region_response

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
