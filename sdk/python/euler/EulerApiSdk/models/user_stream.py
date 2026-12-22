from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.user_stream_earnings_estimate_currency import UserStreamEarningsEstimateCurrency

T = TypeVar("T", bound="UserStream")


@_attrs_define
class UserStream:
    """
    Attributes:
        room_id (str):
        started_at (str): UTC time of the first board snapshot that listed the room for the creator, in the same format
            as a leaderboard's `ts`.
        last_seen_at (str): UTC time of the last board snapshot that listed the room.
        observed_minutes (int): Minutes from the first to the last sighting: the observed length, a floor on the real
            one.
        snapshots (int): Board snapshots that listed the room.
        start_rank (int):
        end_rank (int):
        rank_date (str): UTC rank date of the first sighting.
        diamonds (float | None): Diamonds gained while the room was listed (positive deltas between consecutive
            sightings); null unless the board scores in diamonds.
        earnings_estimate (float | None):
        earnings_estimate_currency (UserStreamEarningsEstimateCurrency):
    """

    room_id: str
    started_at: str
    last_seen_at: str
    observed_minutes: int
    snapshots: int
    start_rank: int
    end_rank: int
    rank_date: str
    diamonds: float | None
    earnings_estimate: float | None
    earnings_estimate_currency: UserStreamEarningsEstimateCurrency
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        room_id = self.room_id

        started_at = self.started_at

        last_seen_at = self.last_seen_at

        observed_minutes = self.observed_minutes

        snapshots = self.snapshots

        start_rank = self.start_rank

        end_rank = self.end_rank

        rank_date = self.rank_date

        diamonds: float | None
        diamonds = self.diamonds

        earnings_estimate: float | None
        earnings_estimate = self.earnings_estimate

        earnings_estimate_currency = self.earnings_estimate_currency.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "room_id": room_id,
                "started_at": started_at,
                "last_seen_at": last_seen_at,
                "observed_minutes": observed_minutes,
                "snapshots": snapshots,
                "start_rank": start_rank,
                "end_rank": end_rank,
                "rank_date": rank_date,
                "diamonds": diamonds,
                "earnings_estimate": earnings_estimate,
                "earnings_estimate_currency": earnings_estimate_currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        room_id = d.pop("room_id")

        started_at = d.pop("started_at")

        last_seen_at = d.pop("last_seen_at")

        observed_minutes = d.pop("observed_minutes")

        snapshots = d.pop("snapshots")

        start_rank = d.pop("start_rank")

        end_rank = d.pop("end_rank")

        rank_date = d.pop("rank_date")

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

        earnings_estimate_currency = UserStreamEarningsEstimateCurrency(d.pop("earnings_estimate_currency"))

        user_stream = cls(
            room_id=room_id,
            started_at=started_at,
            last_seen_at=last_seen_at,
            observed_minutes=observed_minutes,
            snapshots=snapshots,
            start_rank=start_rank,
            end_rank=end_rank,
            rank_date=rank_date,
            diamonds=diamonds,
            earnings_estimate=earnings_estimate,
            earnings_estimate_currency=earnings_estimate_currency,
        )

        user_stream.additional_properties = d
        return user_stream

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
