from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.kick_room_category_parent import KickRoomCategoryParent


T = TypeVar("T", bound="KickRoomCategory")


@_attrs_define
class KickRoomCategory:
    """
    Attributes:
        id (str):
        name (str):
        slug (str):
        tags (list[str]):
        description (None | str):
        is_mature (bool):
        viewers (float): How many are watching the category across Kick.
        is_fallback (bool):
        parent (KickRoomCategoryParent):
    """

    id: str
    name: str
    slug: str
    tags: list[str]
    description: None | str
    is_mature: bool
    viewers: float
    is_fallback: bool
    parent: KickRoomCategoryParent
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        slug = self.slug

        tags = self.tags

        description: None | str
        description = self.description

        is_mature = self.is_mature

        viewers = self.viewers

        is_fallback = self.is_fallback

        parent = self.parent.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "tags": tags,
                "description": description,
                "is_mature": is_mature,
                "viewers": viewers,
                "is_fallback": is_fallback,
                "parent": parent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kick_room_category_parent import KickRoomCategoryParent  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        slug = d.pop("slug")

        tags = cast(list[str], d.pop("tags"))

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        is_mature = d.pop("is_mature")

        viewers = d.pop("viewers")

        is_fallback = d.pop("is_fallback")

        parent = KickRoomCategoryParent.from_dict(d.pop("parent"))

        kick_room_category = cls(
            id=id,
            name=name,
            slug=slug,
            tags=tags,
            description=description,
            is_mature=is_mature,
            viewers=viewers,
            is_fallback=is_fallback,
            parent=parent,
        )

        kick_room_category.additional_properties = d
        return kick_room_category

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
