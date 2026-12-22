from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WebcastActivityBoard")


@_attrs_define
class WebcastActivityBoard:
    """
    Attributes:
        rank_name (str): TikTok's name for the board, as the ranks route answers it.
        starts_at (float): When the board opens, in Unix seconds.
        ends_at (float): When the board closes, in Unix seconds.
    """

    rank_name: str
    starts_at: float
    ends_at: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rank_name = self.rank_name

        starts_at = self.starts_at

        ends_at = self.ends_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rank_name": rank_name,
                "starts_at": starts_at,
                "ends_at": ends_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rank_name = d.pop("rank_name")

        starts_at = d.pop("starts_at")

        ends_at = d.pop("ends_at")

        webcast_activity_board = cls(
            rank_name=rank_name,
            starts_at=starts_at,
            ends_at=ends_at,
        )

        webcast_activity_board.additional_properties = d
        return webcast_activity_board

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
