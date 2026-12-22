from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.caption import Caption


T = TypeVar("T", bound="RetrieveTikTokVideoCaptionsResponse")


@_attrs_define
class RetrieveTikTokVideoCaptionsResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        captions_url (str | Unset): Where the caption file (WebVTT) is served from, as chosen with `x-caption-source`. A
            URL on TikTok expires.
        language (None | str | Unset): TikTok's tag for the language the video is spoken in, such as `eng-US`.
        captions (list[Caption] | Unset): The captions, in the order they are shown.
    """

    code: float
    message: str | Unset = UNSET
    captions_url: str | Unset = UNSET
    language: None | str | Unset = UNSET
    captions: list[Caption] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        captions_url = self.captions_url

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        else:
            language = self.language

        captions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.captions, Unset):
            captions = []
            for captions_item_data in self.captions:
                captions_item = captions_item_data.to_dict()
                captions.append(captions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if captions_url is not UNSET:
            field_dict["captions_url"] = captions_url
        if language is not UNSET:
            field_dict["language"] = language
        if captions is not UNSET:
            field_dict["captions"] = captions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.caption import Caption  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        captions_url = d.pop("captions_url", UNSET)

        def _parse_language(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        language = _parse_language(d.pop("language", UNSET))

        _captions = d.pop("captions", UNSET)
        captions: list[Caption] | Unset = UNSET
        if _captions is not UNSET:
            captions = []
            for captions_item_data in _captions:
                captions_item = Caption.from_dict(captions_item_data)

                captions.append(captions_item)

        retrieve_tik_tok_video_captions_response = cls(
            code=code,
            message=message,
            captions_url=captions_url,
            language=language,
            captions=captions,
        )

        retrieve_tik_tok_video_captions_response.additional_properties = d
        return retrieve_tik_tok_video_captions_response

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
