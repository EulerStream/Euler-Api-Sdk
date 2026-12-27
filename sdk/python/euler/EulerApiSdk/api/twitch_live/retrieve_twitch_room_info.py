from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_twitch_room_info_response import RetrieveTwitchRoomInfoResponse
from ...models.retrieve_twitch_room_info_response_429 import RetrieveTwitchRoomInfoResponse429
from ...models.retrieve_twitch_room_info_response_500 import RetrieveTwitchRoomInfoResponse500
from ...types import Response


def _get_kwargs(
    unique_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/twitch/live/users/{unique_id}/room_info".format(
            unique_id=quote(str(unique_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RetrieveTwitchRoomInfoResponse | RetrieveTwitchRoomInfoResponse429 | RetrieveTwitchRoomInfoResponse500 | None:
    if response.status_code == 200:
        response_200 = RetrieveTwitchRoomInfoResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTwitchRoomInfoResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTwitchRoomInfoResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RetrieveTwitchRoomInfoResponse | RetrieveTwitchRoomInfoResponse429 | RetrieveTwitchRoomInfoResponse500]:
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
) -> Response[RetrieveTwitchRoomInfoResponse | RetrieveTwitchRoomInfoResponse429 | RetrieveTwitchRoomInfoResponse500]:
    """Retrieve a Twitch channel's room by its login: whether it is live, its title, category, viewer count
    and when it started, with the channel's profile. An offline channel answers 200 with `is_live`
    false.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTwitchRoomInfoResponse | RetrieveTwitchRoomInfoResponse429 | RetrieveTwitchRoomInfoResponse500]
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
) -> RetrieveTwitchRoomInfoResponse | RetrieveTwitchRoomInfoResponse429 | RetrieveTwitchRoomInfoResponse500 | None:
    """Retrieve a Twitch channel's room by its login: whether it is live, its title, category, viewer count
    and when it started, with the channel's profile. An offline channel answers 200 with `is_live`
    false.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTwitchRoomInfoResponse | RetrieveTwitchRoomInfoResponse429 | RetrieveTwitchRoomInfoResponse500
    """

    return sync_detailed(
        unique_id=unique_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    unique_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[RetrieveTwitchRoomInfoResponse | RetrieveTwitchRoomInfoResponse429 | RetrieveTwitchRoomInfoResponse500]:
    """Retrieve a Twitch channel's room by its login: whether it is live, its title, category, viewer count
    and when it started, with the channel's profile. An offline channel answers 200 with `is_live`
    false.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTwitchRoomInfoResponse | RetrieveTwitchRoomInfoResponse429 | RetrieveTwitchRoomInfoResponse500]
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
) -> RetrieveTwitchRoomInfoResponse | RetrieveTwitchRoomInfoResponse429 | RetrieveTwitchRoomInfoResponse500 | None:
    """Retrieve a Twitch channel's room by its login: whether it is live, its title, category, viewer count
    and when it started, with the channel's profile. An offline channel answers 200 with `is_live`
    false.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTwitchRoomInfoResponse | RetrieveTwitchRoomInfoResponse429 | RetrieveTwitchRoomInfoResponse500
    """

    return (
        await asyncio_detailed(
            unique_id=unique_id,
            client=client,
        )
    ).parsed
