from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.leaderboard_earnings_period import LeaderboardEarningsPeriod


T = TypeVar("T", bound="LeaderboardEarnings")


@_attrs_define
class LeaderboardEarnings:
    """
    Attributes:
        today (LeaderboardEarningsPeriod):
        yesterday (LeaderboardEarningsPeriod):
        average (LeaderboardEarningsPeriod):
    """

    today: LeaderboardEarningsPeriod
    yesterday: LeaderboardEarningsPeriod
    average: LeaderboardEarningsPeriod
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        today = self.today.to_dict()

        yesterday = self.yesterday.to_dict()

        average = self.average.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "today": today,
                "yesterday": yesterday,
                "average": average,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.leaderboard_earnings_period import LeaderboardEarningsPeriod  # noqa: PLC0415

        d = dict(src_dict)
        today = LeaderboardEarningsPeriod.from_dict(d.pop("today"))

        yesterday = LeaderboardEarningsPeriod.from_dict(d.pop("yesterday"))

        average = LeaderboardEarningsPeriod.from_dict(d.pop("average"))

        leaderboard_earnings = cls(
            today=today,
            yesterday=yesterday,
            average=average,
        )

        leaderboard_earnings.additional_properties = d
        return leaderboard_earnings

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
