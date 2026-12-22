from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_image_set import TikTokImageSet
    from ..models.tik_tok_user_stats import TikTokUserStats


T = TypeVar("T", bound="TikTokUserProfile")


@_attrs_define
class TikTokUserProfile:
    """
    Attributes:
        id (None | str): The numeric TikTok user ID.
        unique_id (None | str): The handle (@ name).
        sec_uid (None | str):
        nickname (None | str):
        bio (None | str):
        is_verified (bool | None):
        avatar (TikTokImageSet):
        is_private (bool | None):
        stats (TikTokUserStats):
        created_at (None | str): When the account was created (ISO 8601).
        language (None | str):
        bio_link (None | str): The link in the account's bio.
        is_organization (bool | None):
        is_seller (bool | None): Whether the account sells on TikTok Shop.
        is_commerce (bool | None): Whether the account is a business account.
        room_id (None | str): The account's LIVE room ID while it is LIVE.
    """

    id: None | str
    unique_id: None | str
    sec_uid: None | str
    nickname: None | str
    bio: None | str
    is_verified: bool | None
    avatar: TikTokImageSet
    is_private: bool | None
    stats: TikTokUserStats
    created_at: None | str
    language: None | str
    bio_link: None | str
    is_organization: bool | None
    is_seller: bool | None
    is_commerce: bool | None
    room_id: None | str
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

        is_private: bool | None
        is_private = self.is_private

        stats = self.stats.to_dict()

        created_at: None | str
        created_at = self.created_at

        language: None | str
        language = self.language

        bio_link: None | str
        bio_link = self.bio_link

        is_organization: bool | None
        is_organization = self.is_organization

        is_seller: bool | None
        is_seller = self.is_seller

        is_commerce: bool | None
        is_commerce = self.is_commerce

        room_id: None | str
        room_id = self.room_id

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
                "is_private": is_private,
                "stats": stats,
                "created_at": created_at,
                "language": language,
                "bio_link": bio_link,
                "is_organization": is_organization,
                "is_seller": is_seller,
                "is_commerce": is_commerce,
                "room_id": room_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_image_set import TikTokImageSet  # noqa: PLC0415
        from ..models.tik_tok_user_stats import TikTokUserStats  # noqa: PLC0415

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

        def _parse_is_private(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_private = _parse_is_private(d.pop("is_private"))

        stats = TikTokUserStats.from_dict(d.pop("stats"))

        def _parse_created_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_at = _parse_created_at(d.pop("created_at"))

        def _parse_language(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        language = _parse_language(d.pop("language"))

        def _parse_bio_link(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        bio_link = _parse_bio_link(d.pop("bio_link"))

        def _parse_is_organization(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_organization = _parse_is_organization(d.pop("is_organization"))

        def _parse_is_seller(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_seller = _parse_is_seller(d.pop("is_seller"))

        def _parse_is_commerce(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_commerce = _parse_is_commerce(d.pop("is_commerce"))

        def _parse_room_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        room_id = _parse_room_id(d.pop("room_id"))

        tik_tok_user_profile = cls(
            id=id,
            unique_id=unique_id,
            sec_uid=sec_uid,
            nickname=nickname,
            bio=bio,
            is_verified=is_verified,
            avatar=avatar,
            is_private=is_private,
            stats=stats,
            created_at=created_at,
            language=language,
            bio_link=bio_link,
            is_organization=is_organization,
            is_seller=is_seller,
            is_commerce=is_commerce,
            room_id=room_id,
        )

        tik_tok_user_profile.additional_properties = d
        return tik_tok_user_profile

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
