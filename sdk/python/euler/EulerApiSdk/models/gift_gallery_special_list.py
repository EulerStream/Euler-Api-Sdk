from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.normal_gift_item import NormalGiftItem


T = TypeVar("T", bound="GiftGallerySpecialList")


@_attrs_define
class GiftGallerySpecialList:
    """A themed, time-boxed set of gallery gifts (`special_gift_lists[]`).

    Attributes:
        title (str):
        gift_source (str):
        start_s (float): Unix seconds.
        end_s (float): Unix seconds.
        gift_list (list[NormalGiftItem]):
    """

    title: str
    gift_source: str
    start_s: float
    end_s: float
    gift_list: list[NormalGiftItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        gift_source = self.gift_source

        start_s = self.start_s

        end_s = self.end_s

        gift_list = []
        for gift_list_item_data in self.gift_list:
            gift_list_item = gift_list_item_data.to_dict()
            gift_list.append(gift_list_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "title": title,
                "gift_source": gift_source,
                "start_s": start_s,
                "end_s": end_s,
                "gift_list": gift_list,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.normal_gift_item import NormalGiftItem  # noqa: PLC0415

        d = dict(src_dict)
        title = d.pop("title")

        gift_source = d.pop("gift_source")

        start_s = d.pop("start_s")

        end_s = d.pop("end_s")

        gift_list = []
        _gift_list = d.pop("gift_list")
        for gift_list_item_data in _gift_list:
            gift_list_item = NormalGiftItem.from_dict(gift_list_item_data)

            gift_list.append(gift_list_item)

        gift_gallery_special_list = cls(
            title=title,
            gift_source=gift_source,
            start_s=start_s,
            end_s=end_s,
            gift_list=gift_list,
        )

        gift_gallery_special_list.additional_properties = d
        return gift_gallery_special_list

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
