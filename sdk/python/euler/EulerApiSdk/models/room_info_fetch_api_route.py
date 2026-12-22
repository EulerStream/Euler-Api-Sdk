from enum import StrEnum


class RoomInfoFetchApiRoute(StrEnum):
    ALERTS = "ALERTS"
    CACHE = "CACHE"
    GET_INFO_BY_ROOM_ID = "GET_INFO_BY_ROOM_ID"
    HTML = "HTML"
    PRELOAD_ROOM = "PRELOAD_ROOM"
    ROOM_INFO_BY_ID = "ROOM_INFO_BY_ID"

    def __str__(self) -> str:
        return str(self.value)
