from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ranking_league_level import RankingLeagueLevel
from ..models.ranking_league_name import RankingLeagueName
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gift_gallery_duel_info import GiftGalleryDuelInfo
    from ..models.gift_gallery_ops_info import GiftGalleryOpsInfo
    from ..models.gift_gallery_special_list import GiftGallerySpecialList
    from ..models.normal_gift_item import NormalGiftItem
    from ..models.webcast_gift_gallery_data_current_user_progress import WebcastGiftGalleryDataCurrentUserProgress


T = TypeVar("T", bound="WebcastGiftGalleryData")


@_attrs_define
class WebcastGiftGalleryData:
    """The creator's gift gallery: the fields of the former gallery entrance plus the gallery's own.

    Attributes:
        normal_gifts (list[NormalGiftItem]):
        current_timestamp (float):
        current_period_starts_at (float):
        current_period_ends_at (float):
        class_type (RankingLeagueLevel):
        anchor_ranking_league (RankingLeagueName):
        anchor_nick_name (str):
        anchor_avatar_url (str):
        gallery_ranking_league (str): The league letter class of the gallery ("A" … "D").
        gallery_ranking_icon_url (str):
        period (float): The gallery period as a UTC date, yyyymmdd (e.g. 20261019).
        is_new_gallery_creator (bool):
        ops_gifts (list[NormalGiftItem]):
        ops_info (GiftGalleryOpsInfo): The ops campaign behind `ops_gifts`.
        special_gift_lists (list[GiftGallerySpecialList]):
        gallery_duel_info (GiftGalleryDuelInfo):
        current_user_progress (WebcastGiftGalleryDataCurrentUserProgress | Unset):
    """

    normal_gifts: list[NormalGiftItem]
    current_timestamp: float
    current_period_starts_at: float
    current_period_ends_at: float
    class_type: RankingLeagueLevel
    anchor_ranking_league: RankingLeagueName
    anchor_nick_name: str
    anchor_avatar_url: str
    gallery_ranking_league: str
    gallery_ranking_icon_url: str
    period: float
    is_new_gallery_creator: bool
    ops_gifts: list[NormalGiftItem]
    ops_info: GiftGalleryOpsInfo
    special_gift_lists: list[GiftGallerySpecialList]
    gallery_duel_info: GiftGalleryDuelInfo
    current_user_progress: WebcastGiftGalleryDataCurrentUserProgress | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        normal_gifts = []
        for normal_gifts_item_data in self.normal_gifts:
            normal_gifts_item = normal_gifts_item_data.to_dict()
            normal_gifts.append(normal_gifts_item)

        current_timestamp = self.current_timestamp

        current_period_starts_at = self.current_period_starts_at

        current_period_ends_at = self.current_period_ends_at

        class_type = self.class_type.value

        anchor_ranking_league = self.anchor_ranking_league.value

        anchor_nick_name = self.anchor_nick_name

        anchor_avatar_url = self.anchor_avatar_url

        gallery_ranking_league = self.gallery_ranking_league

        gallery_ranking_icon_url = self.gallery_ranking_icon_url

        period = self.period

        is_new_gallery_creator = self.is_new_gallery_creator

        ops_gifts = []
        for ops_gifts_item_data in self.ops_gifts:
            ops_gifts_item = ops_gifts_item_data.to_dict()
            ops_gifts.append(ops_gifts_item)

        ops_info = self.ops_info.to_dict()

        special_gift_lists = []
        for special_gift_lists_item_data in self.special_gift_lists:
            special_gift_lists_item = special_gift_lists_item_data.to_dict()
            special_gift_lists.append(special_gift_lists_item)

        gallery_duel_info = self.gallery_duel_info.to_dict()

        current_user_progress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_user_progress, Unset):
            current_user_progress = self.current_user_progress.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "normal_gifts": normal_gifts,
                "current_timestamp": current_timestamp,
                "current_period_starts_at": current_period_starts_at,
                "current_period_ends_at": current_period_ends_at,
                "class_type": class_type,
                "anchor_ranking_league": anchor_ranking_league,
                "anchor_nick_name": anchor_nick_name,
                "anchor_avatar_url": anchor_avatar_url,
                "gallery_ranking_league": gallery_ranking_league,
                "gallery_ranking_icon_url": gallery_ranking_icon_url,
                "period": period,
                "is_new_gallery_creator": is_new_gallery_creator,
                "ops_gifts": ops_gifts,
                "ops_info": ops_info,
                "special_gift_lists": special_gift_lists,
                "gallery_duel_info": gallery_duel_info,
            }
        )
        if current_user_progress is not UNSET:
            field_dict["current_user_progress"] = current_user_progress

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gift_gallery_duel_info import GiftGalleryDuelInfo  # noqa: PLC0415
        from ..models.gift_gallery_ops_info import GiftGalleryOpsInfo  # noqa: PLC0415
        from ..models.gift_gallery_special_list import GiftGallerySpecialList  # noqa: PLC0415
        from ..models.normal_gift_item import NormalGiftItem  # noqa: PLC0415
        from ..models.webcast_gift_gallery_data_current_user_progress import (
            WebcastGiftGalleryDataCurrentUserProgress,  # noqa: PLC0415
        )

        d = dict(src_dict)
        normal_gifts = []
        _normal_gifts = d.pop("normal_gifts")
        for normal_gifts_item_data in _normal_gifts:
            normal_gifts_item = NormalGiftItem.from_dict(normal_gifts_item_data)

            normal_gifts.append(normal_gifts_item)

        current_timestamp = d.pop("current_timestamp")

        current_period_starts_at = d.pop("current_period_starts_at")

        current_period_ends_at = d.pop("current_period_ends_at")

        class_type = RankingLeagueLevel(d.pop("class_type"))

        anchor_ranking_league = RankingLeagueName(d.pop("anchor_ranking_league"))

        anchor_nick_name = d.pop("anchor_nick_name")

        anchor_avatar_url = d.pop("anchor_avatar_url")

        gallery_ranking_league = d.pop("gallery_ranking_league")

        gallery_ranking_icon_url = d.pop("gallery_ranking_icon_url")

        period = d.pop("period")

        is_new_gallery_creator = d.pop("is_new_gallery_creator")

        ops_gifts = []
        _ops_gifts = d.pop("ops_gifts")
        for ops_gifts_item_data in _ops_gifts:
            ops_gifts_item = NormalGiftItem.from_dict(ops_gifts_item_data)

            ops_gifts.append(ops_gifts_item)

        ops_info = GiftGalleryOpsInfo.from_dict(d.pop("ops_info"))

        special_gift_lists = []
        _special_gift_lists = d.pop("special_gift_lists")
        for special_gift_lists_item_data in _special_gift_lists:
            special_gift_lists_item = GiftGallerySpecialList.from_dict(special_gift_lists_item_data)

            special_gift_lists.append(special_gift_lists_item)

        gallery_duel_info = GiftGalleryDuelInfo.from_dict(d.pop("gallery_duel_info"))

        _current_user_progress = d.pop("current_user_progress", UNSET)
        current_user_progress: WebcastGiftGalleryDataCurrentUserProgress | Unset
        if isinstance(_current_user_progress, Unset):
            current_user_progress = UNSET
        else:
            current_user_progress = WebcastGiftGalleryDataCurrentUserProgress.from_dict(_current_user_progress)

        webcast_gift_gallery_data = cls(
            normal_gifts=normal_gifts,
            current_timestamp=current_timestamp,
            current_period_starts_at=current_period_starts_at,
            current_period_ends_at=current_period_ends_at,
            class_type=class_type,
            anchor_ranking_league=anchor_ranking_league,
            anchor_nick_name=anchor_nick_name,
            anchor_avatar_url=anchor_avatar_url,
            gallery_ranking_league=gallery_ranking_league,
            gallery_ranking_icon_url=gallery_ranking_icon_url,
            period=period,
            is_new_gallery_creator=is_new_gallery_creator,
            ops_gifts=ops_gifts,
            ops_info=ops_info,
            special_gift_lists=special_gift_lists,
            gallery_duel_info=gallery_duel_info,
            current_user_progress=current_user_progress,
        )

        webcast_gift_gallery_data.additional_properties = d
        return webcast_gift_gallery_data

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
