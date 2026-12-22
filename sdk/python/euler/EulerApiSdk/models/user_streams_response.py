from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.available_webcast_rank_name import AvailableWebcastRankName
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.user_stream import UserStream
    from ..models.user_streams_response_user import UserStreamsResponseUser


T = TypeVar("T", bound="UserStreamsResponse")


@_attrs_define
class UserStreamsResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        user (UserStreamsResponseUser | Unset):
        region (str | Unset):
        rank_name (AvailableWebcastRankName | Unset):
        from_ (str | Unset): Start of the UTC date range, inclusive.
        to (str | Unset): End of the UTC date range, inclusive.
        streams (list[UserStream] | Unset): Newest first.
    """

    code: float
    message: str | Unset = UNSET
    user: UserStreamsResponseUser | Unset = UNSET
    region: str | Unset = UNSET
    rank_name: AvailableWebcastRankName | Unset = UNSET
    from_: str | Unset = UNSET
    to: str | Unset = UNSET
    streams: list[UserStream] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        region = self.region

        rank_name: str | Unset = UNSET
        if not isinstance(self.rank_name, Unset):
            rank_name = self.rank_name.value

        from_ = self.from_

        to = self.to

        streams: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.streams, Unset):
            streams = []
            for streams_item_data in self.streams:
                streams_item = streams_item_data.to_dict()
                streams.append(streams_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if user is not UNSET:
            field_dict["user"] = user
        if region is not UNSET:
            field_dict["region"] = region
        if rank_name is not UNSET:
            field_dict["rank_name"] = rank_name
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if streams is not UNSET:
            field_dict["streams"] = streams

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.user_stream import UserStream  # noqa: PLC0415
        from ..models.user_streams_response_user import UserStreamsResponseUser  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        _user = d.pop("user", UNSET)
        user: UserStreamsResponseUser | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = UserStreamsResponseUser.from_dict(_user)

        region = d.pop("region", UNSET)

        _rank_name = d.pop("rank_name", UNSET)
        rank_name: AvailableWebcastRankName | Unset
        if isinstance(_rank_name, Unset):
            rank_name = UNSET
        else:
            rank_name = AvailableWebcastRankName(_rank_name)

        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        _streams = d.pop("streams", UNSET)
        streams: list[UserStream] | Unset = UNSET
        if _streams is not UNSET:
            streams = []
            for streams_item_data in _streams:
                streams_item = UserStream.from_dict(streams_item_data)

                streams.append(streams_item)

        user_streams_response = cls(
            code=code,
            message=message,
            user=user,
            region=region,
            rank_name=rank_name,
            from_=from_,
            to=to,
            streams=streams,
        )

        user_streams_response.additional_properties = d
        return user_streams_response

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
