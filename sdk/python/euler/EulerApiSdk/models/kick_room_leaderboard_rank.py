from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.kick_room_leaderboard_user import KickRoomLeaderboardUser


T = TypeVar("T", bound="KickRoomLeaderboardRank")


@_attrs_define
class KickRoomLeaderboardRank:
    """
    Attributes:
        rank (float):
        score (float): Kicks gifted in the board's period.
        user (KickRoomLeaderboardUser):
    """

    rank: float
    score: float
    user: KickRoomLeaderboardUser
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rank = self.rank

        score = self.score

        user = self.user.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rank": rank,
                "score": score,
                "user": user,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kick_room_leaderboard_user import KickRoomLeaderboardUser  # noqa: PLC0415

        d = dict(src_dict)
        rank = d.pop("rank")

        score = d.pop("score")

        user = KickRoomLeaderboardUser.from_dict(d.pop("user"))

        kick_room_leaderboard_rank = cls(
            rank=rank,
            score=score,
            user=user,
        )

        kick_room_leaderboard_rank.additional_properties = d
        return kick_room_leaderboard_rank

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
