from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WebcastActivityPhase")


@_attrs_define
class WebcastActivityPhase:
    """
    Attributes:
        name (str):
        starts_at (float): When the phase starts, in Unix seconds.
        ends_at (float): When the phase ends, in Unix seconds.
    """

    name: str
    starts_at: float
    ends_at: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        starts_at = self.starts_at

        ends_at = self.ends_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "starts_at": starts_at,
                "ends_at": ends_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        starts_at = d.pop("starts_at")

        ends_at = d.pop("ends_at")

        webcast_activity_phase = cls(
            name=name,
            starts_at=starts_at,
            ends_at=ends_at,
        )

        webcast_activity_phase.additional_properties = d
        return webcast_activity_phase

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
