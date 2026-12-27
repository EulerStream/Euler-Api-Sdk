from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.webcast_activity_board import WebcastActivityBoard
    from ..models.webcast_activity_phase import WebcastActivityPhase


T = TypeVar("T", bound="WebcastActivityInfoOutput")


@_attrs_define
class WebcastActivityInfoOutput:
    """
    Attributes:
        activity_code (str):
        activity_id (str):
        phase (str): The phase the activity is in now, by its name in `phases`.
        server_time (float): TikTok's clock when it answered, in Unix seconds.
        time_zone_offset (float): The activity's own time zone, in seconds from UTC. Its phases turn over at that zone's
            midnight.
        phases (list[WebcastActivityPhase]):
        boards (list[WebcastActivityBoard]): Every rank board of the activity, open or not.
    """

    activity_code: str
    activity_id: str
    phase: str
    server_time: float
    time_zone_offset: float
    phases: list[WebcastActivityPhase]
    boards: list[WebcastActivityBoard]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        activity_code = self.activity_code

        activity_id = self.activity_id

        phase = self.phase

        server_time = self.server_time

        time_zone_offset = self.time_zone_offset

        phases = []
        for phases_item_data in self.phases:
            phases_item = phases_item_data.to_dict()
            phases.append(phases_item)

        boards = []
        for boards_item_data in self.boards:
            boards_item = boards_item_data.to_dict()
            boards.append(boards_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "activity_code": activity_code,
                "activity_id": activity_id,
                "phase": phase,
                "server_time": server_time,
                "time_zone_offset": time_zone_offset,
                "phases": phases,
                "boards": boards,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webcast_activity_board import WebcastActivityBoard  # noqa: PLC0415
        from ..models.webcast_activity_phase import WebcastActivityPhase  # noqa: PLC0415

        d = dict(src_dict)
        activity_code = d.pop("activity_code")

        activity_id = d.pop("activity_id")

        phase = d.pop("phase")

        server_time = d.pop("server_time")

        time_zone_offset = d.pop("time_zone_offset")

        phases = []
        _phases = d.pop("phases")
        for phases_item_data in _phases:
            phases_item = WebcastActivityPhase.from_dict(phases_item_data)

            phases.append(phases_item)

        boards = []
        _boards = d.pop("boards")
        for boards_item_data in _boards:
            boards_item = WebcastActivityBoard.from_dict(boards_item_data)

            boards.append(boards_item)

        webcast_activity_info_output = cls(
            activity_code=activity_code,
            activity_id=activity_id,
            phase=phase,
            server_time=server_time,
            time_zone_offset=time_zone_offset,
            phases=phases,
            boards=boards,
        )

        webcast_activity_info_output.additional_properties = d
        return webcast_activity_info_output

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
