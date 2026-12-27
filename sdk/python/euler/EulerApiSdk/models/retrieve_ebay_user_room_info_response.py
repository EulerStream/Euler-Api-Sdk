from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ebay_room_info import EbayRoomInfo
    from ..models.ebay_user_profile import EbayUserProfile


T = TypeVar("T", bound="RetrieveEbayUserRoomInfoResponse")


@_attrs_define
class RetrieveEbayUserRoomInfoResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        unique_id (str | Unset):
        user (EbayUserProfile | Unset):
        room_info (EbayRoomInfo | Unset):
    """

    code: float
    message: str | Unset = UNSET
    unique_id: str | Unset = UNSET
    user: EbayUserProfile | Unset = UNSET
    room_info: EbayRoomInfo | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        unique_id = self.unique_id

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        room_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.room_info, Unset):
            room_info = self.room_info.to_dict()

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
        if user is not UNSET:
            field_dict["user"] = user
        if room_info is not UNSET:
            field_dict["room_info"] = room_info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ebay_room_info import EbayRoomInfo  # noqa: PLC0415
        from ..models.ebay_user_profile import EbayUserProfile  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        unique_id = d.pop("unique_id", UNSET)

        _user = d.pop("user", UNSET)
        user: EbayUserProfile | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = EbayUserProfile.from_dict(_user)

        _room_info = d.pop("room_info", UNSET)
        room_info: EbayRoomInfo | Unset
        if isinstance(_room_info, Unset):
            room_info = UNSET
        else:
            room_info = EbayRoomInfo.from_dict(_room_info)

        retrieve_ebay_user_room_info_response = cls(
            code=code,
            message=message,
            unique_id=unique_id,
            user=user,
            room_info=room_info,
        )

        retrieve_ebay_user_room_info_response.additional_properties = d
        return retrieve_ebay_user_room_info_response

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
