from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.spiral_query_page import SpiralQueryPage
    from ..models.spiral_subscription import SpiralSubscription


T = TypeVar("T", bound="ListSpiralSubscriptionsResponse")


@_attrs_define
class ListSpiralSubscriptionsResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        data (list[SpiralSubscription] | Unset):
        page (SpiralQueryPage | Unset):
    """

    code: float
    message: str | Unset = UNSET
    data: list[SpiralSubscription] | Unset = UNSET
    page: SpiralQueryPage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        page: dict[str, Any] | Unset = UNSET
        if not isinstance(self.page, Unset):
            page = self.page.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if data is not UNSET:
            field_dict["data"] = data
        if page is not UNSET:
            field_dict["page"] = page

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.spiral_query_page import SpiralQueryPage  # noqa: PLC0415
        from ..models.spiral_subscription import SpiralSubscription  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        _data = d.pop("data", UNSET)
        data: list[SpiralSubscription] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = SpiralSubscription.from_dict(data_item_data)

                data.append(data_item)

        _page = d.pop("page", UNSET)
        page: SpiralQueryPage | Unset
        if isinstance(_page, Unset):
            page = UNSET
        else:
            page = SpiralQueryPage.from_dict(_page)

        list_spiral_subscriptions_response = cls(
            code=code,
            message=message,
            data=data,
            page=page,
        )

        list_spiral_subscriptions_response.additional_properties = d
        return list_spiral_subscriptions_response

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
