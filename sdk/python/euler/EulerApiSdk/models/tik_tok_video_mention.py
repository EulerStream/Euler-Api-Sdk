from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TikTokVideoMention")


@_attrs_define
class TikTokVideoMention:
    """
    Attributes:
        id (str): The mentioned user's numeric ID.
        unique_id (None | str):
        sec_uid (None | str):
    """

    id: str
    unique_id: None | str
    sec_uid: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        unique_id: None | str
        unique_id = self.unique_id

        sec_uid: None | str
        sec_uid = self.sec_uid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "unique_id": unique_id,
                "sec_uid": sec_uid,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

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

        tik_tok_video_mention = cls(
            id=id,
            unique_id=unique_id,
            sec_uid=sec_uid,
        )

        tik_tok_video_mention.additional_properties = d
        return tik_tok_video_mention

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
