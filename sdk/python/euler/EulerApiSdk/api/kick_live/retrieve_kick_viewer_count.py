from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_kick_viewer_count_response import RetrieveKickViewerCountResponse
from ...models.retrieve_kick_viewer_count_response_429 import RetrieveKickViewerCountResponse429
from ...models.retrieve_kick_viewer_count_response_500 import RetrieveKickViewerCountResponse500
from ...types import Response


def _get_kwargs(
    unique_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/kick/live/users/{unique_id}/viewer_count".format(
            unique_id=quote(str(unique_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RetrieveKickViewerCountResponse | RetrieveKickViewerCountResponse429 | RetrieveKickViewerCountResponse500 | None:
    if response.status_code == 200:
        response_200 = RetrieveKickViewerCountResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveKickViewerCountResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveKickViewerCountResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveKickViewerCountResponse | RetrieveKickViewerCountResponse429 | RetrieveKickViewerCountResponse500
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
    RetrieveKickViewerCountResponse | RetrieveKickViewerCountResponse429 | RetrieveKickViewerCountResponse500
]:
    """Retrieve how many are watching a live Kick room right now, by its channel's handle. Answers 404
    while the channel is offline.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveKickViewerCountResponse | RetrieveKickViewerCountResponse429 | RetrieveKickViewerCountResponse500]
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
) -> RetrieveKickViewerCountResponse | RetrieveKickViewerCountResponse429 | RetrieveKickViewerCountResponse500 | None:
    """Retrieve how many are watching a live Kick room right now, by its channel's handle. Answers 404
    while the channel is offline.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveKickViewerCountResponse | RetrieveKickViewerCountResponse429 | RetrieveKickViewerCountResponse500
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
    RetrieveKickViewerCountResponse | RetrieveKickViewerCountResponse429 | RetrieveKickViewerCountResponse500
]:
    """Retrieve how many are watching a live Kick room right now, by its channel's handle. Answers 404
    while the channel is offline.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveKickViewerCountResponse | RetrieveKickViewerCountResponse429 | RetrieveKickViewerCountResponse500]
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
) -> RetrieveKickViewerCountResponse | RetrieveKickViewerCountResponse429 | RetrieveKickViewerCountResponse500 | None:
    """Retrieve how many are watching a live Kick room right now, by its channel's handle. Answers 404
    while the channel is offline.

    Args:
        unique_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveKickViewerCountResponse | RetrieveKickViewerCountResponse429 | RetrieveKickViewerCountResponse500
    """

    return (
        await asyncio_detailed(
            unique_id=unique_id,
            client=client,
        )
    ).parsed
