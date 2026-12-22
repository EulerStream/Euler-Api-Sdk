from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.shopee_feed_item import ShopeeFeedItem


T = TypeVar("T", bound="ShopeeFeedOutput")


@_attrs_define
class ShopeeFeedOutput:
    """
    Attributes:
        next_offset (float | None):
        has_more (bool):
        next_interval (float | None):
        timestamp (float | None):
        items (list[ShopeeFeedItem]):
    """

    next_offset: float | None
    has_more: bool
    next_interval: float | None
    timestamp: float | None
    items: list[ShopeeFeedItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        next_offset: float | None
        next_offset = self.next_offset

        has_more = self.has_more

        next_interval: float | None
        next_interval = self.next_interval

        timestamp: float | None
        timestamp = self.timestamp

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "next_offset": next_offset,
                "has_more": has_more,
                "next_interval": next_interval,
                "timestamp": timestamp,
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shopee_feed_item import ShopeeFeedItem  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_next_offset(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        next_offset = _parse_next_offset(d.pop("next_offset"))

        has_more = d.pop("has_more")

        def _parse_next_interval(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        next_interval = _parse_next_interval(d.pop("next_interval"))

        def _parse_timestamp(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        timestamp = _parse_timestamp(d.pop("timestamp"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = ShopeeFeedItem.from_dict(items_item_data)

            items.append(items_item)

        shopee_feed_output = cls(
            next_offset=next_offset,
            has_more=has_more,
            next_interval=next_interval,
            timestamp=timestamp,
            items=items,
        )

        shopee_feed_output.additional_properties = d
        return shopee_feed_output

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
