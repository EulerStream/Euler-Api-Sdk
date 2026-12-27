from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_webcast_activity_response_429 import RetrieveWebcastActivityResponse429
from ...models.retrieve_webcast_activity_response_500 import RetrieveWebcastActivityResponse500
from ...models.retrieve_webcast_activity_response_503 import RetrieveWebcastActivityResponse503
from ...models.webcast_activity_response import WebcastActivityResponse
from ...types import Response


def _get_kwargs(
    activity_code: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/live/activities/{activity_code}".format(
            activity_code=quote(str(activity_code), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveWebcastActivityResponse429
    | RetrieveWebcastActivityResponse500
    | RetrieveWebcastActivityResponse503
    | WebcastActivityResponse
    | None
):
    if response.status_code == 200:
        response_200 = WebcastActivityResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveWebcastActivityResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveWebcastActivityResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = RetrieveWebcastActivityResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveWebcastActivityResponse429
    | RetrieveWebcastActivityResponse500
    | RetrieveWebcastActivityResponse503
    | WebcastActivityResponse
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    activity_code: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveWebcastActivityResponse429
    | RetrieveWebcastActivityResponse500
    | RetrieveWebcastActivityResponse503
    | WebcastActivityResponse
]:
    """Retrieve a TikTok LIVE campaign ("activity") by TikTok's own code for it, such as `t_26_fest_r_us`:
    the phase it is in now, its calendar of phases, and every rank board it runs with the dates that
    board is open.

    The code is the one a room's campaign banner carries; the room activities route lists the codes of a
    room's banners. A campaign TikTok runs per region has one code per region.

    Args:
        activity_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveWebcastActivityResponse429 | RetrieveWebcastActivityResponse500 | RetrieveWebcastActivityResponse503 | WebcastActivityResponse]
    """

    kwargs = _get_kwargs(
        activity_code=activity_code,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    activity_code: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveWebcastActivityResponse429
    | RetrieveWebcastActivityResponse500
    | RetrieveWebcastActivityResponse503
    | WebcastActivityResponse
    | None
):
    """Retrieve a TikTok LIVE campaign ("activity") by TikTok's own code for it, such as `t_26_fest_r_us`:
    the phase it is in now, its calendar of phases, and every rank board it runs with the dates that
    board is open.

    The code is the one a room's campaign banner carries; the room activities route lists the codes of a
    room's banners. A campaign TikTok runs per region has one code per region.

    Args:
        activity_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveWebcastActivityResponse429 | RetrieveWebcastActivityResponse500 | RetrieveWebcastActivityResponse503 | WebcastActivityResponse
    """

    return sync_detailed(
        activity_code=activity_code,
        client=client,
    ).parsed


async def asyncio_detailed(
    activity_code: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveWebcastActivityResponse429
    | RetrieveWebcastActivityResponse500
    | RetrieveWebcastActivityResponse503
    | WebcastActivityResponse
]:
    """Retrieve a TikTok LIVE campaign ("activity") by TikTok's own code for it, such as `t_26_fest_r_us`:
    the phase it is in now, its calendar of phases, and every rank board it runs with the dates that
    board is open.

    The code is the one a room's campaign banner carries; the room activities route lists the codes of a
    room's banners. A campaign TikTok runs per region has one code per region.

    Args:
        activity_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveWebcastActivityResponse429 | RetrieveWebcastActivityResponse500 | RetrieveWebcastActivityResponse503 | WebcastActivityResponse]
    """

    kwargs = _get_kwargs(
        activity_code=activity_code,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    activity_code: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveWebcastActivityResponse429
    | RetrieveWebcastActivityResponse500
    | RetrieveWebcastActivityResponse503
    | WebcastActivityResponse
    | None
):
    """Retrieve a TikTok LIVE campaign ("activity") by TikTok's own code for it, such as `t_26_fest_r_us`:
    the phase it is in now, its calendar of phases, and every rank board it runs with the dates that
    board is open.

    The code is the one a room's campaign banner carries; the room activities route lists the codes of a
    room's banners. A campaign TikTok runs per region has one code per region.

    Args:
        activity_code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveWebcastActivityResponse429 | RetrieveWebcastActivityResponse500 | RetrieveWebcastActivityResponse503 | WebcastActivityResponse
    """

    return (
        await asyncio_detailed(
            activity_code=activity_code,
            client=client,
        )
    ).parsed
