from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.kick_subscriber_badge import KickSubscriberBadge
    from ..models.kick_user_socials import KickUserSocials


T = TypeVar("T", bound="KickUserProfile")


@_attrs_define
class KickUserProfile:
    """
    Attributes:
        unique_id (str): The channel's handle.
        numeric_uid (str): The channel's permanent numeric ID. It is also the ID of the channel's room.
        chatroom_id (None | str): The numeric ID of the channel's chatroom.
        nickname (None | str):
        avatar_url (None | str):
        signature (None | str): The channel's bio.
        is_verified (bool):
        is_banned (bool):
        is_reserved (bool):
        followers (float):
        banner_url (None | str):
        offline_banner_url (None | str): The picture shown in place of the stream while the channel is offline.
        subscription_enabled (bool):
        subscriber_badges (list[KickSubscriberBadge]):
        club (None | str):
        socials (KickUserSocials):
    """

    unique_id: str
    numeric_uid: str
    chatroom_id: None | str
    nickname: None | str
    avatar_url: None | str
    signature: None | str
    is_verified: bool
    is_banned: bool
    is_reserved: bool
    followers: float
    banner_url: None | str
    offline_banner_url: None | str
    subscription_enabled: bool
    subscriber_badges: list[KickSubscriberBadge]
    club: None | str
    socials: KickUserSocials
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unique_id = self.unique_id

        numeric_uid = self.numeric_uid

        chatroom_id: None | str
        chatroom_id = self.chatroom_id

        nickname: None | str
        nickname = self.nickname

        avatar_url: None | str
        avatar_url = self.avatar_url

        signature: None | str
        signature = self.signature

        is_verified = self.is_verified

        is_banned = self.is_banned

        is_reserved = self.is_reserved

        followers = self.followers

        banner_url: None | str
        banner_url = self.banner_url

        offline_banner_url: None | str
        offline_banner_url = self.offline_banner_url

        subscription_enabled = self.subscription_enabled

        subscriber_badges = []
        for subscriber_badges_item_data in self.subscriber_badges:
            subscriber_badges_item = subscriber_badges_item_data.to_dict()
            subscriber_badges.append(subscriber_badges_item)

        club: None | str
        club = self.club

        socials = self.socials.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unique_id": unique_id,
                "numeric_uid": numeric_uid,
                "chatroom_id": chatroom_id,
                "nickname": nickname,
                "avatar_url": avatar_url,
                "signature": signature,
                "is_verified": is_verified,
                "is_banned": is_banned,
                "is_reserved": is_reserved,
                "followers": followers,
                "banner_url": banner_url,
                "offline_banner_url": offline_banner_url,
                "subscription_enabled": subscription_enabled,
                "subscriber_badges": subscriber_badges,
                "club": club,
                "socials": socials,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kick_subscriber_badge import KickSubscriberBadge  # noqa: PLC0415
        from ..models.kick_user_socials import KickUserSocials  # noqa: PLC0415

        d = dict(src_dict)
        unique_id = d.pop("unique_id")

        numeric_uid = d.pop("numeric_uid")

        def _parse_chatroom_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        chatroom_id = _parse_chatroom_id(d.pop("chatroom_id"))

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

        is_verified = d.pop("is_verified")

        is_banned = d.pop("is_banned")

        is_reserved = d.pop("is_reserved")

        followers = d.pop("followers")

        def _parse_banner_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        banner_url = _parse_banner_url(d.pop("banner_url"))

        def _parse_offline_banner_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        offline_banner_url = _parse_offline_banner_url(d.pop("offline_banner_url"))

        subscription_enabled = d.pop("subscription_enabled")

        subscriber_badges = []
        _subscriber_badges = d.pop("subscriber_badges")
        for subscriber_badges_item_data in _subscriber_badges:
            subscriber_badges_item = KickSubscriberBadge.from_dict(subscriber_badges_item_data)

            subscriber_badges.append(subscriber_badges_item)

        def _parse_club(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        club = _parse_club(d.pop("club"))

        socials = KickUserSocials.from_dict(d.pop("socials"))

        kick_user_profile = cls(
            unique_id=unique_id,
            numeric_uid=numeric_uid,
            chatroom_id=chatroom_id,
            nickname=nickname,
            avatar_url=avatar_url,
            signature=signature,
            is_verified=is_verified,
            is_banned=is_banned,
            is_reserved=is_reserved,
            followers=followers,
            banner_url=banner_url,
            offline_banner_url=offline_banner_url,
            subscription_enabled=subscription_enabled,
            subscriber_badges=subscriber_badges,
            club=club,
            socials=socials,
        )

        kick_user_profile.additional_properties = d
        return kick_user_profile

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
