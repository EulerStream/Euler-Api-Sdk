from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.shopee_stream_url import ShopeeStreamUrl


T = TypeVar("T", bound="ShopeeRoomInfo")


@_attrs_define
class ShopeeRoomInfo:
    """
    Attributes:
        id (str):
        status (float | None):
        is_live (bool):
        title (None | str):
        cover_url (None | str):
        start_time (float | None):
        viewer_count (float | None):
        stream_urls (list[ShopeeStreamUrl]):
        description (None | str):
        shop_id (None | str):
        chatroom_id (None | str):
        like_count (float | None):
        member_count (float | None):
        item_count (float | None):
        is_seller (bool | None):
    """

    id: str
    status: float | None
    is_live: bool
    title: None | str
    cover_url: None | str
    start_time: float | None
    viewer_count: float | None
    stream_urls: list[ShopeeStreamUrl]
    description: None | str
    shop_id: None | str
    chatroom_id: None | str
    like_count: float | None
    member_count: float | None
    item_count: float | None
    is_seller: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status: float | None
        status = self.status

        is_live = self.is_live

        title: None | str
        title = self.title

        cover_url: None | str
        cover_url = self.cover_url

        start_time: float | None
        start_time = self.start_time

        viewer_count: float | None
        viewer_count = self.viewer_count

        stream_urls = []
        for stream_urls_item_data in self.stream_urls:
            stream_urls_item = stream_urls_item_data.to_dict()
            stream_urls.append(stream_urls_item)

        description: None | str
        description = self.description

        shop_id: None | str
        shop_id = self.shop_id

        chatroom_id: None | str
        chatroom_id = self.chatroom_id

        like_count: float | None
        like_count = self.like_count

        member_count: float | None
        member_count = self.member_count

        item_count: float | None
        item_count = self.item_count

        is_seller: bool | None
        is_seller = self.is_seller

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
                "is_live": is_live,
                "title": title,
                "cover_url": cover_url,
                "start_time": start_time,
                "viewer_count": viewer_count,
                "stream_urls": stream_urls,
                "description": description,
                "shop_id": shop_id,
                "chatroom_id": chatroom_id,
                "like_count": like_count,
                "member_count": member_count,
                "item_count": item_count,
                "is_seller": is_seller,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shopee_stream_url import ShopeeStreamUrl  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_status(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        status = _parse_status(d.pop("status"))

        is_live = d.pop("is_live")

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        def _parse_cover_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cover_url = _parse_cover_url(d.pop("cover_url"))

        def _parse_start_time(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        start_time = _parse_start_time(d.pop("start_time"))

        def _parse_viewer_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        viewer_count = _parse_viewer_count(d.pop("viewer_count"))

        stream_urls = []
        _stream_urls = d.pop("stream_urls")
        for stream_urls_item_data in _stream_urls:
            stream_urls_item = ShopeeStreamUrl.from_dict(stream_urls_item_data)

            stream_urls.append(stream_urls_item)

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_shop_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        shop_id = _parse_shop_id(d.pop("shop_id"))

        def _parse_chatroom_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        chatroom_id = _parse_chatroom_id(d.pop("chatroom_id"))

        def _parse_like_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        like_count = _parse_like_count(d.pop("like_count"))

        def _parse_member_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        member_count = _parse_member_count(d.pop("member_count"))

        def _parse_item_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        item_count = _parse_item_count(d.pop("item_count"))

        def _parse_is_seller(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_seller = _parse_is_seller(d.pop("is_seller"))

        shopee_room_info = cls(
            id=id,
            status=status,
            is_live=is_live,
            title=title,
            cover_url=cover_url,
            start_time=start_time,
            viewer_count=viewer_count,
            stream_urls=stream_urls,
            description=description,
            shop_id=shop_id,
            chatroom_id=chatroom_id,
            like_count=like_count,
            member_count=member_count,
            item_count=item_count,
            is_seller=is_seller,
        )

        shopee_room_info.additional_properties = d
        return shopee_room_info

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
