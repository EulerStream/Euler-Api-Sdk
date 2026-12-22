from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GiftGalleryDuelParticipant")


@_attrs_define
class GiftGalleryDuelParticipant:
    """One side of a gallery duel. Zeroed when there is no duel.

    Attributes:
        id (str): TikTok user id; "0" when unset.
        nick_name (str):
        avatar_url (str):
        num_lit_up (float):
        num_total (float):
        opt_out_duel (bool):
    """

    id: str
    nick_name: str
    avatar_url: str
    num_lit_up: float
    num_total: float
    opt_out_duel: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        nick_name = self.nick_name

        avatar_url = self.avatar_url

        num_lit_up = self.num_lit_up

        num_total = self.num_total

        opt_out_duel = self.opt_out_duel

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "nick_name": nick_name,
                "avatar_url": avatar_url,
                "num_lit_up": num_lit_up,
                "num_total": num_total,
                "opt_out_duel": opt_out_duel,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        nick_name = d.pop("nick_name")

        avatar_url = d.pop("avatar_url")

        num_lit_up = d.pop("num_lit_up")

        num_total = d.pop("num_total")

        opt_out_duel = d.pop("opt_out_duel")

        gift_gallery_duel_participant = cls(
            id=id,
            nick_name=nick_name,
            avatar_url=avatar_url,
            num_lit_up=num_lit_up,
            num_total=num_total,
            opt_out_duel=opt_out_duel,
        )

        gift_gallery_duel_participant.additional_properties = d
        return gift_gallery_duel_participant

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
