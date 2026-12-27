from enum import StrEnum


class ConnectRefusalReason(StrEnum):
    AGE_RESTRICTED = "age_restricted"
    CONTENT_CLASSIFICATION = "content_classification"
    GATED = "gated"
    LIMITED_AUDIENCE = "limited_audience"
    LIVE_RESTRICTED = "live_restricted"
    REGION_BLOCKED = "region_blocked"
    RESTRICTED_MODE = "restricted_mode"
    ROOM_ENDED = "room_ended"
    ROOM_ENDED_OR_RESTRICTED = "room_ended_or_restricted"
    SUBSCRIBERS_ONLY = "subscribers_only"
    VIEWER_KICKED = "viewer_kicked"

    def __str__(self) -> str:
        return str(self.value)
