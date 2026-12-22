from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_webcast_activity_anchor_ranks_response_429 import RetrieveWebcastActivityAnchorRanksResponse429
from ...models.retrieve_webcast_activity_anchor_ranks_response_500 import RetrieveWebcastActivityAnchorRanksResponse500
from ...models.retrieve_webcast_activity_anchor_ranks_response_503 import RetrieveWebcastActivityAnchorRanksResponse503
from ...models.webcast_activity_anchor_ranks_response import WebcastActivityAnchorRanksResponse
from ...types import Response


def _get_kwargs(
    activity_code: str,
    numeric_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/live/activities/{activity_code}/anchors/{numeric_id}/ranks".format(
            activity_code=quote(str(activity_code), safe=""),
            numeric_id=quote(str(numeric_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveWebcastActivityAnchorRanksResponse429
    | RetrieveWebcastActivityAnchorRanksResponse500
    | RetrieveWebcastActivityAnchorRanksResponse503
    | WebcastActivityAnchorRanksResponse
    | None
):
    if response.status_code == 200:
        response_200 = WebcastActivityAnchorRanksResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveWebcastActivityAnchorRanksResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveWebcastActivityAnchorRanksResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = RetrieveWebcastActivityAnchorRanksResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveWebcastActivityAnchorRanksResponse429
    | RetrieveWebcastActivityAnchorRanksResponse500
    | RetrieveWebcastActivityAnchorRanksResponse503
    | WebcastActivityAnchorRanksResponse
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    activity_code: str,
    numeric_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveWebcastActivityAnchorRanksResponse429
    | RetrieveWebcastActivityAnchorRanksResponse500
    | RetrieveWebcastActivityAnchorRanksResponse503
    | WebcastActivityAnchorRanksResponse
]:
    """Retrieve where a TikTok LIVE anchor (host) stands in a campaign ("activity"): their place and score
    on every rank board of the activity they are on, whether that standing is final, and the place
    TikTok measures them against.

    Every board of the activity is asked, so the anchor's track or round need not be known. A board the
    anchor has neither a place nor a score on is left out, as is one that has not opened yet; an anchor
    on none of them gets an empty list.

    Args:
        activity_code (str):
        numeric_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveWebcastActivityAnchorRanksResponse429 | RetrieveWebcastActivityAnchorRanksResponse500 | RetrieveWebcastActivityAnchorRanksResponse503 | WebcastActivityAnchorRanksResponse]
    """

    kwargs = _get_kwargs(
        activity_code=activity_code,
        numeric_id=numeric_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    activity_code: str,
    numeric_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveWebcastActivityAnchorRanksResponse429
    | RetrieveWebcastActivityAnchorRanksResponse500
    | RetrieveWebcastActivityAnchorRanksResponse503
    | WebcastActivityAnchorRanksResponse
    | None
):
    """Retrieve where a TikTok LIVE anchor (host) stands in a campaign ("activity"): their place and score
    on every rank board of the activity they are on, whether that standing is final, and the place
    TikTok measures them against.

    Every board of the activity is asked, so the anchor's track or round need not be known. A board the
    anchor has neither a place nor a score on is left out, as is one that has not opened yet; an anchor
    on none of them gets an empty list.

    Args:
        activity_code (str):
        numeric_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveWebcastActivityAnchorRanksResponse429 | RetrieveWebcastActivityAnchorRanksResponse500 | RetrieveWebcastActivityAnchorRanksResponse503 | WebcastActivityAnchorRanksResponse
    """

    return sync_detailed(
        activity_code=activity_code,
        numeric_id=numeric_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    activity_code: str,
    numeric_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    RetrieveWebcastActivityAnchorRanksResponse429
    | RetrieveWebcastActivityAnchorRanksResponse500
    | RetrieveWebcastActivityAnchorRanksResponse503
    | WebcastActivityAnchorRanksResponse
]:
    """Retrieve where a TikTok LIVE anchor (host) stands in a campaign ("activity"): their place and score
    on every rank board of the activity they are on, whether that standing is final, and the place
    TikTok measures them against.

    Every board of the activity is asked, so the anchor's track or round need not be known. A board the
    anchor has neither a place nor a score on is left out, as is one that has not opened yet; an anchor
    on none of them gets an empty list.

    Args:
        activity_code (str):
        numeric_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveWebcastActivityAnchorRanksResponse429 | RetrieveWebcastActivityAnchorRanksResponse500 | RetrieveWebcastActivityAnchorRanksResponse503 | WebcastActivityAnchorRanksResponse]
    """

    kwargs = _get_kwargs(
        activity_code=activity_code,
        numeric_id=numeric_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    activity_code: str,
    numeric_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    RetrieveWebcastActivityAnchorRanksResponse429
    | RetrieveWebcastActivityAnchorRanksResponse500
    | RetrieveWebcastActivityAnchorRanksResponse503
    | WebcastActivityAnchorRanksResponse
    | None
):
    """Retrieve where a TikTok LIVE anchor (host) stands in a campaign ("activity"): their place and score
    on every rank board of the activity they are on, whether that standing is final, and the place
    TikTok measures them against.

    Every board of the activity is asked, so the anchor's track or round need not be known. A board the
    anchor has neither a place nor a score on is left out, as is one that has not opened yet; an anchor
    on none of them gets an empty list.

    Args:
        activity_code (str):
        numeric_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveWebcastActivityAnchorRanksResponse429 | RetrieveWebcastActivityAnchorRanksResponse500 | RetrieveWebcastActivityAnchorRanksResponse503 | WebcastActivityAnchorRanksResponse
    """

    return (
        await asyncio_detailed(
            activity_code=activity_code,
            numeric_id=numeric_id,
            client=client,
        )
    ).parsed
