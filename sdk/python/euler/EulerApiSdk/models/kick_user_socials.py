from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="KickUserSocials")


@_attrs_define
class KickUserSocials:
    """
    Attributes:
        instagram (None | str):
        twitter (None | str):
        youtube (None | str):
        discord (None | str):
        tiktok (None | str):
        facebook (None | str):
    """

    instagram: None | str
    twitter: None | str
    youtube: None | str
    discord: None | str
    tiktok: None | str
    facebook: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        instagram: None | str
        instagram = self.instagram

        twitter: None | str
        twitter = self.twitter

        youtube: None | str
        youtube = self.youtube

        discord: None | str
        discord = self.discord

        tiktok: None | str
        tiktok = self.tiktok

        facebook: None | str
        facebook = self.facebook

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "instagram": instagram,
                "twitter": twitter,
                "youtube": youtube,
                "discord": discord,
                "tiktok": tiktok,
                "facebook": facebook,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_instagram(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        instagram = _parse_instagram(d.pop("instagram"))

        def _parse_twitter(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        twitter = _parse_twitter(d.pop("twitter"))

        def _parse_youtube(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        youtube = _parse_youtube(d.pop("youtube"))

        def _parse_discord(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        discord = _parse_discord(d.pop("discord"))

        def _parse_tiktok(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tiktok = _parse_tiktok(d.pop("tiktok"))

        def _parse_facebook(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        facebook = _parse_facebook(d.pop("facebook"))

        kick_user_socials = cls(
            instagram=instagram,
            twitter=twitter,
            youtube=youtube,
            discord=discord,
            tiktok=tiktok,
            facebook=facebook,
        )

        kick_user_socials.additional_properties = d
        return kick_user_socials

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
