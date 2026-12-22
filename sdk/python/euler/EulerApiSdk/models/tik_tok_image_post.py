from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_image_post_image import TikTokImagePostImage


T = TypeVar("T", bound="TikTokImagePost")


@_attrs_define
class TikTokImagePost:
    """
    Attributes:
        title (None | str):
        cover_urls (list[str]):
        images (list[TikTokImagePostImage]):
    """

    title: None | str
    cover_urls: list[str]
    images: list[TikTokImagePostImage]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title: None | str
        title = self.title

        cover_urls = self.cover_urls

        images = []
        for images_item_data in self.images:
            images_item = images_item_data.to_dict()
            images.append(images_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "title": title,
                "cover_urls": cover_urls,
                "images": images,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_image_post_image import TikTokImagePostImage  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        cover_urls = cast(list[str], d.pop("cover_urls"))

        images = []
        _images = d.pop("images")
        for images_item_data in _images:
            images_item = TikTokImagePostImage.from_dict(images_item_data)

            images.append(images_item)

        tik_tok_image_post = cls(
            title=title,
            cover_urls=cover_urls,
            images=images,
        )

        tik_tok_image_post.additional_properties = d
        return tik_tok_image_post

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
