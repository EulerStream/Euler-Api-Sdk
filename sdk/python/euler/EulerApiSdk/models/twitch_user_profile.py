from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TwitchUserProfile")


@_attrs_define
class TwitchUserProfile:
    """
    Attributes:
        unique_id (str): The channel's login.
        numeric_uid (str): The channel's permanent numeric ID. It is also the ID of the channel's room.
        nickname (str): The channel's display name.
    """

    unique_id: str
    numeric_uid: str
    nickname: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unique_id = self.unique_id

        numeric_uid = self.numeric_uid

        nickname = self.nickname

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "unique_id": unique_id,
                "numeric_uid": numeric_uid,
                "nickname": nickname,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        unique_id = d.pop("unique_id")

        numeric_uid = d.pop("numeric_uid")

        nickname = d.pop("nickname")

        twitch_user_profile = cls(
            unique_id=unique_id,
            numeric_uid=numeric_uid,
            nickname=nickname,
        )

        twitch_user_profile.additional_properties = d
        return twitch_user_profile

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
