from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tik_tok_search_result import TikTokSearchResult


T = TypeVar("T", bound="SearchTikTokGeneralResponse")


@_attrs_define
class SearchTikTokGeneralResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        page (float | Unset): The page that was fetched.
        page_size (float | Unset): How many results TikTok pages by. A page may hold fewer.
        has_more (bool | Unset): True while another page exists.
        results (list[TikTokSearchResult] | Unset):
    """

    code: float
    message: str | Unset = UNSET
    page: float | Unset = UNSET
    page_size: float | Unset = UNSET
    has_more: bool | Unset = UNSET
    results: list[TikTokSearchResult] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        page = self.page

        page_size = self.page_size

        has_more = self.has_more

        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if page is not UNSET:
            field_dict["page"] = page
        if page_size is not UNSET:
            field_dict["page_size"] = page_size
        if has_more is not UNSET:
            field_dict["has_more"] = has_more
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_search_result import TikTokSearchResult  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        page = d.pop("page", UNSET)

        page_size = d.pop("page_size", UNSET)

        has_more = d.pop("has_more", UNSET)

        _results = d.pop("results", UNSET)
        results: list[TikTokSearchResult] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = TikTokSearchResult.from_dict(results_item_data)

                results.append(results_item)

        search_tik_tok_general_response = cls(
            code=code,
            message=message,
            page=page,
            page_size=page_size,
            has_more=has_more,
            results=results,
        )

        search_tik_tok_general_response.additional_properties = d
        return search_tik_tok_general_response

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
