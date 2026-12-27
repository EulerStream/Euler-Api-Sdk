from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EbayLiveEventOptions")


@_attrs_define
class EbayLiveEventOptions:
    """
    Attributes:
        enable_auctions_auto_charge (bool):
        enable_in_stream_xo (bool):
        auction_v2_bid_experience (str):
        enable_max_bid (bool):
        enable_websocket_place_bid (bool):
    """

    enable_auctions_auto_charge: bool
    enable_in_stream_xo: bool
    auction_v2_bid_experience: str
    enable_max_bid: bool
    enable_websocket_place_bid: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enable_auctions_auto_charge = self.enable_auctions_auto_charge

        enable_in_stream_xo = self.enable_in_stream_xo

        auction_v2_bid_experience = self.auction_v2_bid_experience

        enable_max_bid = self.enable_max_bid

        enable_websocket_place_bid = self.enable_websocket_place_bid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enable_auctions_auto_charge": enable_auctions_auto_charge,
                "enable_in_stream_xo": enable_in_stream_xo,
                "auction_v2_bid_experience": auction_v2_bid_experience,
                "enable_max_bid": enable_max_bid,
                "enable_websocket_place_bid": enable_websocket_place_bid,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enable_auctions_auto_charge = d.pop("enable_auctions_auto_charge")

        enable_in_stream_xo = d.pop("enable_in_stream_xo")

        auction_v2_bid_experience = d.pop("auction_v2_bid_experience")

        enable_max_bid = d.pop("enable_max_bid")

        enable_websocket_place_bid = d.pop("enable_websocket_place_bid")

        ebay_live_event_options = cls(
            enable_auctions_auto_charge=enable_auctions_auto_charge,
            enable_in_stream_xo=enable_in_stream_xo,
            auction_v2_bid_experience=auction_v2_bid_experience,
            enable_max_bid=enable_max_bid,
            enable_websocket_place_bid=enable_websocket_place_bid,
        )

        ebay_live_event_options.additional_properties = d
        return ebay_live_event_options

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
