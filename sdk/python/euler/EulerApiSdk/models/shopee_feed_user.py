from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ShopeeFeedUser")


@_attrs_define
class ShopeeFeedUser:
    """
    Attributes:
        unique_id (None | str):
        numeric_uid (str):
        nickname (None | str):
        avatar_url (None | str):
        signature (None | str):
        is_verified (bool | None):
        followers (float | None):
        shop_id (None | str):
        is_seller (bool | None):
    """

    unique_id: None | str
    numeric_uid: str
    nickname: None | str
    avatar_url: None | str
    signature: None | str
    is_verified: bool | None
    followers: float | None
    shop_id: None | str
    is_seller: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unique_id: None | str
        unique_id = self.unique_id

        numeric_uid = self.numeric_uid

        nickname: None | str
        nickname = self.nickname

        avatar_url: None | str
        avatar_url = self.avatar_url

        signature: None | str
        signature = self.signature

        is_verified: bool | None
        is_verified = self.is_verified

        followers: float | None
        followers = self.followers

        shop_id: None | str
        shop_id = self.shop_id

        is_seller: bool | None
        is_seller = self.is_seller

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unique_id": unique_id,
                "numeric_uid": numeric_uid,
                "nickname": nickname,
                "avatar_url": avatar_url,
                "signature": signature,
                "is_verified": is_verified,
                "followers": followers,
                "shop_id": shop_id,
                "is_seller": is_seller,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_unique_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unique_id = _parse_unique_id(d.pop("unique_id"))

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

        def _parse_signature(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        signature = _parse_signature(d.pop("signature"))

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

        def _parse_shop_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        shop_id = _parse_shop_id(d.pop("shop_id"))

        def _parse_is_seller(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_seller = _parse_is_seller(d.pop("is_seller"))

        shopee_feed_user = cls(
            unique_id=unique_id,
            numeric_uid=numeric_uid,
            nickname=nickname,
            avatar_url=avatar_url,
            signature=signature,
            is_verified=is_verified,
            followers=followers,
            shop_id=shop_id,
            is_seller=is_seller,
        )

        shopee_feed_user.additional_properties = d
        return shopee_feed_user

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
