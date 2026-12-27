from enum import StrEnum


class RoomResolutionReason(StrEnum):
    LIVE_RESTRICTED = "live_restricted"
    NO_LIVE_PROFILE = "no_live_profile"

    def __str__(self) -> str:
        return str(self.value)
