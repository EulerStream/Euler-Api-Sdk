import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.available_webcast_rank_name import AvailableWebcastRankName
from ...models.get_user_streams_response_429 import GetUserStreamsResponse429
from ...models.get_user_streams_response_500 import GetUserStreamsResponse500
from ...models.get_user_streams_response_503 import GetUserStreamsResponse503
from ...models.ranking_region import RankingRegion
from ...models.user_streams_response import UserStreamsResponse
from ...types import UNSET, Response


def _get_kwargs(
    region: RankingRegion,
    rank_name: AvailableWebcastRankName,
    numeric_id: str,
    *,
    from_: datetime.datetime,
    to: datetime.datetime,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/live/rankings/catalog/leaderboards/{region}/{rank_name}/anchors/{numeric_id}/streams".format(
            region=quote(str(region), safe=""),
            rank_name=quote(str(rank_name), safe=""),
            numeric_id=quote(str(numeric_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetUserStreamsResponse429 | GetUserStreamsResponse500 | GetUserStreamsResponse503 | UserStreamsResponse | None:
    if response.status_code == 200:
        response_200 = UserStreamsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = GetUserStreamsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetUserStreamsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = GetUserStreamsResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetUserStreamsResponse429 | GetUserStreamsResponse500 | GetUserStreamsResponse503 | UserStreamsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    region: RankingRegion,
    rank_name: AvailableWebcastRankName,
    numeric_id: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
) -> Response[GetUserStreamsResponse429 | GetUserStreamsResponse500 | GetUserStreamsResponse503 | UserStreamsResponse]:
    """Retrieve the list of Room IDs in which a creator was observed in the Top 99 of the given
    TikTok LIVE board over a UTC date range, newest first, with their estimated earnings across each
    stream (daily board only; every other board reports null earnings).

    Requests to catalogue endpoints do NOT count towards normal API limits.

    Args:
        region (RankingRegion):
        rank_name (AvailableWebcastRankName):
        numeric_id (str):
        from_ (datetime.datetime):
        to (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetUserStreamsResponse429 | GetUserStreamsResponse500 | GetUserStreamsResponse503 | UserStreamsResponse]
    """

    kwargs = _get_kwargs(
        region=region,
        rank_name=rank_name,
        numeric_id=numeric_id,
        from_=from_,
        to=to,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    region: RankingRegion,
    rank_name: AvailableWebcastRankName,
    numeric_id: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
) -> GetUserStreamsResponse429 | GetUserStreamsResponse500 | GetUserStreamsResponse503 | UserStreamsResponse | None:
    """Retrieve the list of Room IDs in which a creator was observed in the Top 99 of the given
    TikTok LIVE board over a UTC date range, newest first, with their estimated earnings across each
    stream (daily board only; every other board reports null earnings).

    Requests to catalogue endpoints do NOT count towards normal API limits.

    Args:
        region (RankingRegion):
        rank_name (AvailableWebcastRankName):
        numeric_id (str):
        from_ (datetime.datetime):
        to (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetUserStreamsResponse429 | GetUserStreamsResponse500 | GetUserStreamsResponse503 | UserStreamsResponse
    """

    return sync_detailed(
        region=region,
        rank_name=rank_name,
        numeric_id=numeric_id,
        client=client,
        from_=from_,
        to=to,
    ).parsed


async def asyncio_detailed(
    region: RankingRegion,
    rank_name: AvailableWebcastRankName,
    numeric_id: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
) -> Response[GetUserStreamsResponse429 | GetUserStreamsResponse500 | GetUserStreamsResponse503 | UserStreamsResponse]:
    """Retrieve the list of Room IDs in which a creator was observed in the Top 99 of the given
    TikTok LIVE board over a UTC date range, newest first, with their estimated earnings across each
    stream (daily board only; every other board reports null earnings).

    Requests to catalogue endpoints do NOT count towards normal API limits.

    Args:
        region (RankingRegion):
        rank_name (AvailableWebcastRankName):
        numeric_id (str):
        from_ (datetime.datetime):
        to (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetUserStreamsResponse429 | GetUserStreamsResponse500 | GetUserStreamsResponse503 | UserStreamsResponse]
    """

    kwargs = _get_kwargs(
        region=region,
        rank_name=rank_name,
        numeric_id=numeric_id,
        from_=from_,
        to=to,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    region: RankingRegion,
    rank_name: AvailableWebcastRankName,
    numeric_id: str,
    *,
    client: AuthenticatedClient,
    from_: datetime.datetime,
    to: datetime.datetime,
) -> GetUserStreamsResponse429 | GetUserStreamsResponse500 | GetUserStreamsResponse503 | UserStreamsResponse | None:
    """Retrieve the list of Room IDs in which a creator was observed in the Top 99 of the given
    TikTok LIVE board over a UTC date range, newest first, with their estimated earnings across each
    stream (daily board only; every other board reports null earnings).

    Requests to catalogue endpoints do NOT count towards normal API limits.

    Args:
        region (RankingRegion):
        rank_name (AvailableWebcastRankName):
        numeric_id (str):
        from_ (datetime.datetime):
        to (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetUserStreamsResponse429 | GetUserStreamsResponse500 | GetUserStreamsResponse503 | UserStreamsResponse
    """

    return (
        await asyncio_detailed(
            region=region,
            rank_name=rank_name,
            numeric_id=numeric_id,
            client=client,
            from_=from_,
            to=to,
        )
    ).parsed
