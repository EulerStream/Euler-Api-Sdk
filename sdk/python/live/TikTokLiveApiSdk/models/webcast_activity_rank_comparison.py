from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WebcastActivityRankComparison")


@_attrs_define
class WebcastActivityRankComparison:
    """
    Attributes:
        target_rank (float):
        target_score (str):
        delta_score (str): The score the user is short of the target by.
    """

    target_rank: float
    target_score: str
    delta_score: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target_rank = self.target_rank

        target_score = self.target_score

        delta_score = self.delta_score

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "target_rank": target_rank,
                "target_score": target_score,
                "delta_score": delta_score,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        target_rank = d.pop("target_rank")

        target_score = d.pop("target_score")

        delta_score = d.pop("delta_score")

        webcast_activity_rank_comparison = cls(
            target_rank=target_rank,
            target_score=target_score,
            delta_score=delta_score,
        )

        webcast_activity_rank_comparison.additional_properties = d
        return webcast_activity_rank_comparison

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
