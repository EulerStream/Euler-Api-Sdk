from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WhatnotSellerRating")


@_attrs_define
class WhatnotSellerRating:
    """
    Attributes:
        overall (float | None): The seller's average rating.
        num_reviews (float | None): How many reviews the rating is from.
    """

    overall: float | None
    num_reviews: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        overall: float | None
        overall = self.overall

        num_reviews: float | None
        num_reviews = self.num_reviews

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "overall": overall,
                "num_reviews": num_reviews,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_overall(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        overall = _parse_overall(d.pop("overall"))

        def _parse_num_reviews(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        num_reviews = _parse_num_reviews(d.pop("num_reviews"))

        whatnot_seller_rating = cls(
            overall=overall,
            num_reviews=num_reviews,
        )

        whatnot_seller_rating.additional_properties = d
        return whatnot_seller_rating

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
