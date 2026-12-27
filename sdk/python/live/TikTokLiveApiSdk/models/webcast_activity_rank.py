from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.webcast_activity_rank_comparison import WebcastActivityRankComparison


T = TypeVar("T", bound="WebcastActivityRank")


@_attrs_define
class WebcastActivityRank:
    """
    Attributes:
        rank_name (str):
        rank (float | None): The user's place on the board; null while they have a score but no place.
        score (str): A decimal string: some boards score in fractions.
        is_settled (bool): The board has closed and this standing is final.
        comparison (WebcastActivityRankComparison):
    """

    rank_name: str
    rank: float | None
    score: str
    is_settled: bool
    comparison: WebcastActivityRankComparison
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rank_name = self.rank_name

        rank: float | None
        rank = self.rank

        score = self.score

        is_settled = self.is_settled

        comparison = self.comparison.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rank_name": rank_name,
                "rank": rank,
                "score": score,
                "is_settled": is_settled,
                "comparison": comparison,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webcast_activity_rank_comparison import WebcastActivityRankComparison  # noqa: PLC0415

        d = dict(src_dict)
        rank_name = d.pop("rank_name")

        def _parse_rank(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        rank = _parse_rank(d.pop("rank"))

        score = d.pop("score")

        is_settled = d.pop("is_settled")

        comparison = WebcastActivityRankComparison.from_dict(d.pop("comparison"))

        webcast_activity_rank = cls(
            rank_name=rank_name,
            rank=rank,
            score=score,
            is_settled=is_settled,
            comparison=comparison,
        )

        webcast_activity_rank.additional_properties = d
        return webcast_activity_rank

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
