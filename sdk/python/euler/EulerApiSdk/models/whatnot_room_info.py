from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.whatnot_category import WhatnotCategory
    from ..models.whatnot_tag import WhatnotTag


T = TypeVar("T", bound="WhatnotRoomInfo")


@_attrs_define
class WhatnotRoomInfo:
    """
    Attributes:
        id (None | str): The live livestream's ID; null while offline.
        status (None | str): The livestream's state (`PLAYING` while live); null while offline.
        is_live (bool):
        title (None | str):
        viewer_count (float | None):
        start_time (float | None): When the livestream started, in Unix seconds.
        stream_service (None | str): The stream service the room plays on: `agora` or `ivs`.
        thumbnail_url (None | str): The livestream's thumbnail; a signed URL passed through as Whatnot gave it.
        pinned_product_id (None | str): The ID of the product pinned to the room, when one is.
        categories (list[WhatnotCategory]):
        tags (list[WhatnotTag]):
    """

    id: None | str
    status: None | str
    is_live: bool
    title: None | str
    viewer_count: float | None
    start_time: float | None
    stream_service: None | str
    thumbnail_url: None | str
    pinned_product_id: None | str
    categories: list[WhatnotCategory]
    tags: list[WhatnotTag]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: None | str
        id = self.id

        status: None | str
        status = self.status

        is_live = self.is_live

        title: None | str
        title = self.title

        viewer_count: float | None
        viewer_count = self.viewer_count

        start_time: float | None
        start_time = self.start_time

        stream_service: None | str
        stream_service = self.stream_service

        thumbnail_url: None | str
        thumbnail_url = self.thumbnail_url

        pinned_product_id: None | str
        pinned_product_id = self.pinned_product_id

        categories = []
        for categories_item_data in self.categories:
            categories_item = categories_item_data.to_dict()
            categories.append(categories_item)

        tags = []
        for tags_item_data in self.tags:
            tags_item = tags_item_data.to_dict()
            tags.append(tags_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
                "is_live": is_live,
                "title": title,
                "viewer_count": viewer_count,
                "start_time": start_time,
                "stream_service": stream_service,
                "thumbnail_url": thumbnail_url,
                "pinned_product_id": pinned_product_id,
                "categories": categories,
                "tags": tags,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.whatnot_category import WhatnotCategory  # noqa: PLC0415
        from ..models.whatnot_tag import WhatnotTag  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))

        is_live = d.pop("is_live")

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        def _parse_viewer_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        viewer_count = _parse_viewer_count(d.pop("viewer_count"))

        def _parse_start_time(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        start_time = _parse_start_time(d.pop("start_time"))

        def _parse_stream_service(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stream_service = _parse_stream_service(d.pop("stream_service"))

        def _parse_thumbnail_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnail_url"))

        def _parse_pinned_product_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pinned_product_id = _parse_pinned_product_id(d.pop("pinned_product_id"))

        categories = []
        _categories = d.pop("categories")
        for categories_item_data in _categories:
            categories_item = WhatnotCategory.from_dict(categories_item_data)

            categories.append(categories_item)

        tags = []
        _tags = d.pop("tags")
        for tags_item_data in _tags:
            tags_item = WhatnotTag.from_dict(tags_item_data)

            tags.append(tags_item)

        whatnot_room_info = cls(
            id=id,
            status=status,
            is_live=is_live,
            title=title,
            viewer_count=viewer_count,
            start_time=start_time,
            stream_service=stream_service,
            thumbnail_url=thumbnail_url,
            pinned_product_id=pinned_product_id,
            categories=categories,
            tags=tags,
        )

        whatnot_room_info.additional_properties = d
        return whatnot_room_info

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
