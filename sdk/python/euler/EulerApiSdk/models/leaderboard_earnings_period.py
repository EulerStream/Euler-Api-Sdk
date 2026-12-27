from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.leaderboard_earnings_period_earnings_estimate_currency import (
    LeaderboardEarningsPeriodEarningsEstimateCurrency,
)

T = TypeVar("T", bound="LeaderboardEarningsPeriod")


@_attrs_define
class LeaderboardEarningsPeriod:
    """
    Attributes:
        diamonds (float | None): Diamonds held by the board's creators at the day's final snapshot, summed; null when
            the board does not score in diamonds or the day has no snapshot.
        earnings_estimate (float | None):
        earnings_estimate_currency (LeaderboardEarningsPeriodEarningsEstimateCurrency):
    """

    diamonds: float | None
    earnings_estimate: float | None
    earnings_estimate_currency: LeaderboardEarningsPeriodEarningsEstimateCurrency
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        diamonds: float | None
        diamonds = self.diamonds

        earnings_estimate: float | None
        earnings_estimate = self.earnings_estimate

        earnings_estimate_currency = self.earnings_estimate_currency.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "diamonds": diamonds,
                "earnings_estimate": earnings_estimate,
                "earnings_estimate_currency": earnings_estimate_currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_diamonds(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        diamonds = _parse_diamonds(d.pop("diamonds"))

        def _parse_earnings_estimate(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        earnings_estimate = _parse_earnings_estimate(d.pop("earnings_estimate"))

        earnings_estimate_currency = LeaderboardEarningsPeriodEarningsEstimateCurrency(
            d.pop("earnings_estimate_currency")
        )

        leaderboard_earnings_period = cls(
            diamonds=diamonds,
            earnings_estimate=earnings_estimate,
            earnings_estimate_currency=earnings_estimate_currency,
        )

        leaderboard_earnings_period.additional_properties = d
        return leaderboard_earnings_period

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
