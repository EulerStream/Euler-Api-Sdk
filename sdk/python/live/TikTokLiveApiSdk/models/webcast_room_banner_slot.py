from enum import StrEnum


class WebcastRoomBannerSlot(StrEnum):
    ACTIVITY_TOP_RIGHT = "activity_top_right"
    BOTTOM_RIGHT = "bottom_right"
    GIFT_PANEL = "gift_panel"
    LIVE_SCENE = "live_scene"
    MIDDLE = "middle"
    TOP_LEFT = "top_left"
    TOP_RIGHT = "top_right"

    def __str__(self) -> str:
        return str(self.value)
