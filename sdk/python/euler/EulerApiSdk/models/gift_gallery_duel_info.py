from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.gift_gallery_duel_participant import GiftGalleryDuelParticipant


T = TypeVar("T", bound="GiftGalleryDuelInfo")


@_attrs_define
class GiftGalleryDuelInfo:
    """
    Attributes:
        duel_status (float):
        opt_out_all_time (bool):
        self_info (GiftGalleryDuelParticipant): One side of a gallery duel. Zeroed when there is no duel.
        opponent_info (GiftGalleryDuelParticipant): One side of a gallery duel. Zeroed when there is no duel.
    """

    duel_status: float
    opt_out_all_time: bool
    self_info: GiftGalleryDuelParticipant
    opponent_info: GiftGalleryDuelParticipant
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        duel_status = self.duel_status

        opt_out_all_time = self.opt_out_all_time

        self_info = self.self_info.to_dict()

        opponent_info = self.opponent_info.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "duel_status": duel_status,
                "opt_out_all_time": opt_out_all_time,
                "self_info": self_info,
                "opponent_info": opponent_info,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gift_gallery_duel_participant import GiftGalleryDuelParticipant  # noqa: PLC0415

        d = dict(src_dict)
        duel_status = d.pop("duel_status")

        opt_out_all_time = d.pop("opt_out_all_time")

        self_info = GiftGalleryDuelParticipant.from_dict(d.pop("self_info"))

        opponent_info = GiftGalleryDuelParticipant.from_dict(d.pop("opponent_info"))

        gift_gallery_duel_info = cls(
            duel_status=duel_status,
            opt_out_all_time=opt_out_all_time,
            self_info=self_info,
            opponent_info=opponent_info,
        )

        gift_gallery_duel_info.additional_properties = d
        return gift_gallery_duel_info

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
