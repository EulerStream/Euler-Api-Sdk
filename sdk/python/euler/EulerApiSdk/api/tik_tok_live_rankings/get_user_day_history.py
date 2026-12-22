import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.available_webcast_rank_name import AvailableWebcastRankName
from ...models.get_user_day_history_response_429 import GetUserDayHistoryResponse429
from ...models.get_user_day_history_response_500 import GetUserDayHistoryResponse500
from ...models.get_user_day_history_response_503 import GetUserDayHistoryResponse503
from ...models.ranking_region import RankingRegion
from ...models.user_day_history_response import UserDayHistoryResponse
from ...types import Response


def _get_kwargs(
    region: RankingRegion,
    rank_name: AvailableWebcastRankName,
    numeric_id: str,
    date: datetime.datetime,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/live/rankings/catalog/leaderboards/{region}/{rank_name}/anchors/{numeric_id}/history/{date}".format(
            region=quote(str(region), safe=""),
            rank_name=quote(str(rank_name), safe=""),
            numeric_id=quote(str(numeric_id), safe=""),
            date=quote(str(date), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    GetUserDayHistoryResponse429
    | GetUserDayHistoryResponse500
    | GetUserDayHistoryResponse503
    | UserDayHistoryResponse
    | None
):
    if response.status_code == 200:
        response_200 = UserDayHistoryResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = GetUserDayHistoryResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = GetUserDayHistoryResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = GetUserDayHistoryResponse503.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    GetUserDayHistoryResponse429 | GetUserDayHistoryResponse500 | GetUserDayHistoryResponse503 | UserDayHistoryResponse
]:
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
    date: datetime.datetime,
    *,
    client: AuthenticatedClient,
) -> Response[
    GetUserDayHistoryResponse429 | GetUserDayHistoryResponse500 | GetUserDayHistoryResponse503 | UserDayHistoryResponse
]:
    """Retrieve every intraday datapoint recorded for a creator on a given board
    for a single UTC date, oldest first. Consecutive points carry the day's
    cumulative score as it grew — the deltas between them are the creator's
    per-interval earnings (e.g. for an earnings-per-hour view).

    Requests to catalogue endpoints do NOT count towards normal API limits.

    Args:
        region (RankingRegion):
        rank_name (AvailableWebcastRankName):
        numeric_id (str):
        date (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetUserDayHistoryResponse429 | GetUserDayHistoryResponse500 | GetUserDayHistoryResponse503 | UserDayHistoryResponse]
    """

    kwargs = _get_kwargs(
        region=region,
        rank_name=rank_name,
        numeric_id=numeric_id,
        date=date,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    region: RankingRegion,
    rank_name: AvailableWebcastRankName,
    numeric_id: str,
    date: datetime.datetime,
    *,
    client: AuthenticatedClient,
) -> (
    GetUserDayHistoryResponse429
    | GetUserDayHistoryResponse500
    | GetUserDayHistoryResponse503
    | UserDayHistoryResponse
    | None
):
    """Retrieve every intraday datapoint recorded for a creator on a given board
    for a single UTC date, oldest first. Consecutive points carry the day's
    cumulative score as it grew — the deltas between them are the creator's
    per-interval earnings (e.g. for an earnings-per-hour view).

    Requests to catalogue endpoints do NOT count towards normal API limits.

    Args:
        region (RankingRegion):
        rank_name (AvailableWebcastRankName):
        numeric_id (str):
        date (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetUserDayHistoryResponse429 | GetUserDayHistoryResponse500 | GetUserDayHistoryResponse503 | UserDayHistoryResponse
    """

    return sync_detailed(
        region=region,
        rank_name=rank_name,
        numeric_id=numeric_id,
        date=date,
        client=client,
    ).parsed


async def asyncio_detailed(
    region: RankingRegion,
    rank_name: AvailableWebcastRankName,
    numeric_id: str,
    date: datetime.datetime,
    *,
    client: AuthenticatedClient,
) -> Response[
    GetUserDayHistoryResponse429 | GetUserDayHistoryResponse500 | GetUserDayHistoryResponse503 | UserDayHistoryResponse
]:
    """Retrieve every intraday datapoint recorded for a creator on a given board
    for a single UTC date, oldest first. Consecutive points carry the day's
    cumulative score as it grew — the deltas between them are the creator's
    per-interval earnings (e.g. for an earnings-per-hour view).

    Requests to catalogue endpoints do NOT count towards normal API limits.

    Args:
        region (RankingRegion):
        rank_name (AvailableWebcastRankName):
        numeric_id (str):
        date (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetUserDayHistoryResponse429 | GetUserDayHistoryResponse500 | GetUserDayHistoryResponse503 | UserDayHistoryResponse]
    """

    kwargs = _get_kwargs(
        region=region,
        rank_name=rank_name,
        numeric_id=numeric_id,
        date=date,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    region: RankingRegion,
    rank_name: AvailableWebcastRankName,
    numeric_id: str,
    date: datetime.datetime,
    *,
    client: AuthenticatedClient,
) -> (
    GetUserDayHistoryResponse429
    | GetUserDayHistoryResponse500
    | GetUserDayHistoryResponse503
    | UserDayHistoryResponse
    | None
):
    """Retrieve every intraday datapoint recorded for a creator on a given board
    for a single UTC date, oldest first. Consecutive points carry the day's
    cumulative score as it grew — the deltas between them are the creator's
    per-interval earnings (e.g. for an earnings-per-hour view).

    Requests to catalogue endpoints do NOT count towards normal API limits.

    Args:
        region (RankingRegion):
        rank_name (AvailableWebcastRankName):
        numeric_id (str):
        date (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetUserDayHistoryResponse429 | GetUserDayHistoryResponse500 | GetUserDayHistoryResponse503 | UserDayHistoryResponse
    """

    return (
        await asyncio_detailed(
            region=region,
            rank_name=rank_name,
            numeric_id=numeric_id,
            date=date,
            client=client,
        )
    ).parsed
