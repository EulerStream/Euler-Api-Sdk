from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EbayUserProfile")


@_attrs_define
class EbayUserProfile:
    """
    Attributes:
        unique_id (str): The seller's eBay username.
        numeric_uid (str): The seller's internal eBay Live id.
        nickname (str):
        profile_picture_url (None | str):
        follower_count (float | None):
        item_sold_count (float | None):
    """

    unique_id: str
    numeric_uid: str
    nickname: str
    profile_picture_url: None | str
    follower_count: float | None
    item_sold_count: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unique_id = self.unique_id

        numeric_uid = self.numeric_uid

        nickname = self.nickname

        profile_picture_url: None | str
        profile_picture_url = self.profile_picture_url

        follower_count: float | None
        follower_count = self.follower_count

        item_sold_count: float | None
        item_sold_count = self.item_sold_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unique_id": unique_id,
                "numeric_uid": numeric_uid,
                "nickname": nickname,
                "profile_picture_url": profile_picture_url,
                "follower_count": follower_count,
                "item_sold_count": item_sold_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unique_id = d.pop("unique_id")

        numeric_uid = d.pop("numeric_uid")

        nickname = d.pop("nickname")

        def _parse_profile_picture_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        profile_picture_url = _parse_profile_picture_url(d.pop("profile_picture_url"))

        def _parse_follower_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        follower_count = _parse_follower_count(d.pop("follower_count"))

        def _parse_item_sold_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        item_sold_count = _parse_item_sold_count(d.pop("item_sold_count"))

        ebay_user_profile = cls(
            unique_id=unique_id,
            numeric_uid=numeric_uid,
            nickname=nickname,
            profile_picture_url=profile_picture_url,
            follower_count=follower_count,
            item_sold_count=item_sold_count,
        )

        ebay_user_profile.additional_properties = d
        return ebay_user_profile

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
