from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.kick_room_leaderboard_board import KickRoomLeaderboardBoard


T = TypeVar("T", bound="KickRoomLeaderboard")


@_attrs_define
class KickRoomLeaderboard:
    """
    Attributes:
        room_id (str):
        lifetime (KickRoomLeaderboardBoard):
        month (KickRoomLeaderboardBoard):
        week (KickRoomLeaderboardBoard):
    """

    room_id: str
    lifetime: KickRoomLeaderboardBoard
    month: KickRoomLeaderboardBoard
    week: KickRoomLeaderboardBoard
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        room_id = self.room_id

        lifetime = self.lifetime.to_dict()

        month = self.month.to_dict()

        week = self.week.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "room_id": room_id,
                "lifetime": lifetime,
                "month": month,
                "week": week,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kick_room_leaderboard_board import KickRoomLeaderboardBoard  # noqa: PLC0415

        d = dict(src_dict)
        room_id = d.pop("room_id")

        lifetime = KickRoomLeaderboardBoard.from_dict(d.pop("lifetime"))

        month = KickRoomLeaderboardBoard.from_dict(d.pop("month"))

        week = KickRoomLeaderboardBoard.from_dict(d.pop("week"))

        kick_room_leaderboard = cls(
            room_id=room_id,
            lifetime=lifetime,
            month=month,
            week=week,
        )

        kick_room_leaderboard.additional_properties = d
        return kick_room_leaderboard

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
