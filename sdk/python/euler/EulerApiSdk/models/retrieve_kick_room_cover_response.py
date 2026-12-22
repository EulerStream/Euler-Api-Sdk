from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.kick_room_cover_url import KickRoomCoverUrl


T = TypeVar("T", bound="RetrieveKickRoomCoverResponse")


@_attrs_define
class RetrieveKickRoomCoverResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        unique_id (str | Unset):
        room_id (str | Unset):
        cover_url (str | Unset):
        cover_urls (list[KickRoomCoverUrl] | Unset):
    """

    code: float
    message: str | Unset = UNSET
    unique_id: str | Unset = UNSET
    room_id: str | Unset = UNSET
    cover_url: str | Unset = UNSET
    cover_urls: list[KickRoomCoverUrl] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        unique_id = self.unique_id

        room_id = self.room_id

        cover_url = self.cover_url

        cover_urls: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cover_urls, Unset):
            cover_urls = []
            for cover_urls_item_data in self.cover_urls:
                cover_urls_item = cover_urls_item_data.to_dict()
                cover_urls.append(cover_urls_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if unique_id is not UNSET:
            field_dict["unique_id"] = unique_id
        if room_id is not UNSET:
            field_dict["room_id"] = room_id
        if cover_url is not UNSET:
            field_dict["cover_url"] = cover_url
        if cover_urls is not UNSET:
            field_dict["cover_urls"] = cover_urls

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kick_room_cover_url import KickRoomCoverUrl  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        unique_id = d.pop("unique_id", UNSET)

        room_id = d.pop("room_id", UNSET)

        cover_url = d.pop("cover_url", UNSET)

        _cover_urls = d.pop("cover_urls", UNSET)
        cover_urls: list[KickRoomCoverUrl] | Unset = UNSET
        if _cover_urls is not UNSET:
            cover_urls = []
            for cover_urls_item_data in _cover_urls:
                cover_urls_item = KickRoomCoverUrl.from_dict(cover_urls_item_data)

                cover_urls.append(cover_urls_item)

        retrieve_kick_room_cover_response = cls(
            code=code,
            message=message,
            unique_id=unique_id,
            room_id=room_id,
            cover_url=cover_url,
            cover_urls=cover_urls,
        )

        retrieve_kick_room_cover_response.additional_properties = d
        return retrieve_kick_room_cover_response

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
