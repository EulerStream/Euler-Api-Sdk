from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.shopee_feed_user import ShopeeFeedUser
    from ..models.shopee_room_info import ShopeeRoomInfo


T = TypeVar("T", bound="ShopeeFeedItem")


@_attrs_define
class ShopeeFeedItem:
    """
    Attributes:
        user (ShopeeFeedUser):
        room_info (ShopeeRoomInfo):
        item_type (float):
        endpage_url (None | str):
    """

    user: ShopeeFeedUser
    room_info: ShopeeRoomInfo
    item_type: float
    endpage_url: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user = self.user.to_dict()

        room_info = self.room_info.to_dict()

        item_type = self.item_type

        endpage_url: None | str
        endpage_url = self.endpage_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user": user,
                "room_info": room_info,
                "item_type": item_type,
                "endpage_url": endpage_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shopee_feed_user import ShopeeFeedUser  # noqa: PLC0415
        from ..models.shopee_room_info import ShopeeRoomInfo  # noqa: PLC0415

        d = dict(src_dict)
        user = ShopeeFeedUser.from_dict(d.pop("user"))

        room_info = ShopeeRoomInfo.from_dict(d.pop("room_info"))

        item_type = d.pop("item_type")

        def _parse_endpage_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        endpage_url = _parse_endpage_url(d.pop("endpage_url"))

        shopee_feed_item = cls(
            user=user,
            room_info=room_info,
            item_type=item_type,
            endpage_url=endpage_url,
        )

        shopee_feed_item.additional_properties = d
        return shopee_feed_item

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
