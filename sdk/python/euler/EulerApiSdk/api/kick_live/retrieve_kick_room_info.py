from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_kick_room_info_response import RetrieveKickRoomInfoResponse
from ...models.retrieve_kick_room_info_response_429 import RetrieveKickRoomInfoResponse429
from ...models.retrieve_kick_room_info_response_500 import RetrieveKickRoomInfoResponse500
from ...types import Response


def _get_kwargs(
    unique_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/kick/live/users/{unique_id}/room_info".format(
            unique_id=quote(str(unique_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RetrieveKickRoomInfoResponse | RetrieveKickRoomInfoResponse429 | RetrieveKickRoomInfoResponse500 | None:
    if response.status_code == 200:
        response_200 = RetrieveKickRoomInfoResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveKickRoomInfoResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveKickRoomInfoResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RetrieveKickRoomInfoResponse | RetrieveKickRoomInfoResponse429 | RetrieveKickRoomInfoResponse500]:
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
) -> Response[RetrieveKickRoomInfoResponse | RetrieveKickRoomInfoResponse429 | RetrieveKickRoomInfoResponse500]:
    """Retrieve a Kick channel's room by its handle: whether it is live, its title, categories, viewer
    count and stream URL, with the channel's profile. An offline channel answers 200 with `is_live`
    false.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveKickRoomInfoResponse | RetrieveKickRoomInfoResponse429 | RetrieveKickRoomInfoResponse500]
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
) -> RetrieveKickRoomInfoResponse | RetrieveKickRoomInfoResponse429 | RetrieveKickRoomInfoResponse500 | None:
    """Retrieve a Kick channel's room by its handle: whether it is live, its title, categories, viewer
    count and stream URL, with the channel's profile. An offline channel answers 200 with `is_live`
    false.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveKickRoomInfoResponse | RetrieveKickRoomInfoResponse429 | RetrieveKickRoomInfoResponse500
    """

    return sync_detailed(
        unique_id=unique_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[RetrieveKickRoomInfoResponse | RetrieveKickRoomInfoResponse429 | RetrieveKickRoomInfoResponse500]:
    """Retrieve a Kick channel's room by its handle: whether it is live, its title, categories, viewer
    count and stream URL, with the channel's profile. An offline channel answers 200 with `is_live`
    false.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveKickRoomInfoResponse | RetrieveKickRoomInfoResponse429 | RetrieveKickRoomInfoResponse500]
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
) -> RetrieveKickRoomInfoResponse | RetrieveKickRoomInfoResponse429 | RetrieveKickRoomInfoResponse500 | None:
    """Retrieve a Kick channel's room by its handle: whether it is live, its title, categories, viewer
    count and stream URL, with the channel's profile. An offline channel answers 200 with `is_live`
    false.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveKickRoomInfoResponse | RetrieveKickRoomInfoResponse429 | RetrieveKickRoomInfoResponse500
    """

    return (
        await asyncio_detailed(
            unique_id=unique_id,
            client=client,
        )
    ).parsed
