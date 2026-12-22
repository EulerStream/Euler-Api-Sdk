from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.whatnot_seller_rating import WhatnotSellerRating


T = TypeVar("T", bound="WhatnotUserProfile")


@_attrs_define
class WhatnotUserProfile:
    """
    Attributes:
        unique_id (str): The seller's canonical lowercase username.
        numeric_uid (str): The seller's numeric user ID.
        nickname (None | str):
        avatar_url (None | str):
        is_verified (bool | None): Whether Whatnot has verified the seller.
        followers (float | None):
        sold_count (float | None): How many items the seller has sold.
        seller_rating (WhatnotSellerRating):
    """

    unique_id: str
    numeric_uid: str
    nickname: None | str
    avatar_url: None | str
    is_verified: bool | None
    followers: float | None
    sold_count: float | None
    seller_rating: WhatnotSellerRating
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unique_id = self.unique_id

        numeric_uid = self.numeric_uid

        nickname: None | str
        nickname = self.nickname

        avatar_url: None | str
        avatar_url = self.avatar_url

        is_verified: bool | None
        is_verified = self.is_verified

        followers: float | None
        followers = self.followers

        sold_count: float | None
        sold_count = self.sold_count

        seller_rating = self.seller_rating.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unique_id": unique_id,
                "numeric_uid": numeric_uid,
                "nickname": nickname,
                "avatar_url": avatar_url,
                "is_verified": is_verified,
                "followers": followers,
                "sold_count": sold_count,
                "seller_rating": seller_rating,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.whatnot_seller_rating import WhatnotSellerRating  # noqa: PLC0415

        d = dict(src_dict)
        unique_id = d.pop("unique_id")

        numeric_uid = d.pop("numeric_uid")

        def _parse_nickname(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        nickname = _parse_nickname(d.pop("nickname"))

        def _parse_avatar_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        avatar_url = _parse_avatar_url(d.pop("avatar_url"))

        def _parse_is_verified(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_verified = _parse_is_verified(d.pop("is_verified"))

        def _parse_followers(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        followers = _parse_followers(d.pop("followers"))

        def _parse_sold_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        sold_count = _parse_sold_count(d.pop("sold_count"))

        seller_rating = WhatnotSellerRating.from_dict(d.pop("seller_rating"))

        whatnot_user_profile = cls(
            unique_id=unique_id,
            numeric_uid=numeric_uid,
            nickname=nickname,
            avatar_url=avatar_url,
            is_verified=is_verified,
            followers=followers,
            sold_count=sold_count,
            seller_rating=seller_rating,
        )

        whatnot_user_profile.additional_properties = d
        return whatnot_user_profile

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
