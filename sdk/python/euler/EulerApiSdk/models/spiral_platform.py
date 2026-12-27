from enum import StrEnum


class SpiralPlatform(StrEnum):
    EBAY = "ebay"
    KICK = "kick"
    SHOPEE = "shopee"
    TIKTOK = "tiktok"
    TWITCH = "twitch"
    WHATNOT = "whatnot"
    YOUTUBE = "youtube"

    def __str__(self) -> str:
        return str(self.value)
