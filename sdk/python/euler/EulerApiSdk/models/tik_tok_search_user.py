from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_image_set import TikTokImageSet


T = TypeVar("T", bound="TikTokSearchUser")


@_attrs_define
class TikTokSearchUser:
    """
    Attributes:
        id (None | str): The numeric TikTok user ID.
        unique_id (None | str): The handle (@ name).
        sec_uid (None | str):
        nickname (None | str):
        bio (None | str):
        is_verified (bool | None):
        avatar (TikTokImageSet):
        follower_count (float | None):
        like_count (float | None): Likes received across the account's videos.
    """

    id: None | str
    unique_id: None | str
    sec_uid: None | str
    nickname: None | str
    bio: None | str
    is_verified: bool | None
    avatar: TikTokImageSet
    follower_count: float | None
    like_count: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: None | str
        id = self.id

        unique_id: None | str
        unique_id = self.unique_id

        sec_uid: None | str
        sec_uid = self.sec_uid

        nickname: None | str
        nickname = self.nickname

        bio: None | str
        bio = self.bio

        is_verified: bool | None
        is_verified = self.is_verified

        avatar = self.avatar.to_dict()

        follower_count: float | None
        follower_count = self.follower_count

        like_count: float | None
        like_count = self.like_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "unique_id": unique_id,
                "sec_uid": sec_uid,
                "nickname": nickname,
                "bio": bio,
                "is_verified": is_verified,
                "avatar": avatar,
                "follower_count": follower_count,
                "like_count": like_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_image_set import TikTokImageSet  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        def _parse_unique_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unique_id = _parse_unique_id(d.pop("unique_id"))

        def _parse_sec_uid(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sec_uid = _parse_sec_uid(d.pop("sec_uid"))

        def _parse_nickname(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        nickname = _parse_nickname(d.pop("nickname"))

        def _parse_bio(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        bio = _parse_bio(d.pop("bio"))

        def _parse_is_verified(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_verified = _parse_is_verified(d.pop("is_verified"))

        avatar = TikTokImageSet.from_dict(d.pop("avatar"))

        def _parse_follower_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        follower_count = _parse_follower_count(d.pop("follower_count"))

        def _parse_like_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        like_count = _parse_like_count(d.pop("like_count"))

        tik_tok_search_user = cls(
            id=id,
            unique_id=unique_id,
            sec_uid=sec_uid,
            nickname=nickname,
            bio=bio,
            is_verified=is_verified,
            avatar=avatar,
            follower_count=follower_count,
            like_count=like_count,
        )

        tik_tok_search_user.additional_properties = d
        return tik_tok_search_user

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
