from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_you_tube_room_info_response import RetrieveYouTubeRoomInfoResponse
from ...models.retrieve_you_tube_room_info_response_429 import RetrieveYouTubeRoomInfoResponse429
from ...models.retrieve_you_tube_room_info_response_500 import RetrieveYouTubeRoomInfoResponse500
from ...types import Response


def _get_kwargs(
    unique_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/youtube/live/users/{unique_id}/room_info".format(
            unique_id=quote(str(unique_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RetrieveYouTubeRoomInfoResponse | RetrieveYouTubeRoomInfoResponse429 | RetrieveYouTubeRoomInfoResponse500 | None:
    if response.status_code == 200:
        response_200 = RetrieveYouTubeRoomInfoResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveYouTubeRoomInfoResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveYouTubeRoomInfoResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveYouTubeRoomInfoResponse | RetrieveYouTubeRoomInfoResponse429 | RetrieveYouTubeRoomInfoResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveYouTubeRoomInfoResponse | RetrieveYouTubeRoomInfoResponse429 | RetrieveYouTubeRoomInfoResponse500
]:
    """Retrieve a YouTube channel's room by its @handle or channel ID, or a live video's room by the
    video's ID: whether it is live, the ID of the live video (the room's ID), its title, viewer count
    and when it went on air, and its owner. An offline channel answers 200 with `is_live` false; a
    channel YouTube does not have, or a video it cannot play, answers 404.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveYouTubeRoomInfoResponse | RetrieveYouTubeRoomInfoResponse429 | RetrieveYouTubeRoomInfoResponse500]
    """

    kwargs = _get_kwargs(
        unique_id=unique_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> RetrieveYouTubeRoomInfoResponse | RetrieveYouTubeRoomInfoResponse429 | RetrieveYouTubeRoomInfoResponse500 | None:
    """Retrieve a YouTube channel's room by its @handle or channel ID, or a live video's room by the
    video's ID: whether it is live, the ID of the live video (the room's ID), its title, viewer count
    and when it went on air, and its owner. An offline channel answers 200 with `is_live` false; a
    channel YouTube does not have, or a video it cannot play, answers 404.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveYouTubeRoomInfoResponse | RetrieveYouTubeRoomInfoResponse429 | RetrieveYouTubeRoomInfoResponse500
    """

    return sync_detailed(
        unique_id=unique_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveYouTubeRoomInfoResponse | RetrieveYouTubeRoomInfoResponse429 | RetrieveYouTubeRoomInfoResponse500
]:
    """Retrieve a YouTube channel's room by its @handle or channel ID, or a live video's room by the
    video's ID: whether it is live, the ID of the live video (the room's ID), its title, viewer count
    and when it went on air, and its owner. An offline channel answers 200 with `is_live` false; a
    channel YouTube does not have, or a video it cannot play, answers 404.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveYouTubeRoomInfoResponse | RetrieveYouTubeRoomInfoResponse429 | RetrieveYouTubeRoomInfoResponse500]
    """

    kwargs = _get_kwargs(
        unique_id=unique_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> RetrieveYouTubeRoomInfoResponse | RetrieveYouTubeRoomInfoResponse429 | RetrieveYouTubeRoomInfoResponse500 | None:
    """Retrieve a YouTube channel's room by its @handle or channel ID, or a live video's room by the
    video's ID: whether it is live, the ID of the live video (the room's ID), its title, viewer count
    and when it went on air, and its owner. An offline channel answers 200 with `is_live` false; a
    channel YouTube does not have, or a video it cannot play, answers 404.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveYouTubeRoomInfoResponse | RetrieveYouTubeRoomInfoResponse429 | RetrieveYouTubeRoomInfoResponse500
    """

    return (
        await asyncio_detailed(
            unique_id=unique_id,
            client=client,
        )
    ).parsed
