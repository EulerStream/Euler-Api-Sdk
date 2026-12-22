from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RetrieveKickViewerCountResponse")


@_attrs_define
class RetrieveKickViewerCountResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        unique_id (str | Unset):
        room_id (str | Unset):
        viewer_count (float | Unset):
        show_viewer_count (bool | Unset): Whether the channel shows its viewer count.
    """

    code: float
    message: str | Unset = UNSET
    unique_id: str | Unset = UNSET
    room_id: str | Unset = UNSET
    viewer_count: float | Unset = UNSET
    show_viewer_count: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        unique_id = self.unique_id

        room_id = self.room_id

        viewer_count = self.viewer_count

        show_viewer_count = self.show_viewer_count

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
        if viewer_count is not UNSET:
            field_dict["viewer_count"] = viewer_count
        if show_viewer_count is not UNSET:
            field_dict["show_viewer_count"] = show_viewer_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        unique_id = d.pop("unique_id", UNSET)

        room_id = d.pop("room_id", UNSET)

        viewer_count = d.pop("viewer_count", UNSET)

        show_viewer_count = d.pop("show_viewer_count", UNSET)

        retrieve_kick_viewer_count_response = cls(
            code=code,
            message=message,
            unique_id=unique_id,
            room_id=room_id,
            viewer_count=viewer_count,
            show_viewer_count=show_viewer_count,
        )

        retrieve_kick_viewer_count_response.additional_properties = d
        return retrieve_kick_viewer_count_response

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
