from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.search_tik_tok_users_catalog_response import SearchTikTokUsersCatalogResponse
from ...models.search_tik_tok_users_catalog_response_429 import SearchTikTokUsersCatalogResponse429
from ...models.search_tik_tok_users_catalog_response_500 import SearchTikTokUsersCatalogResponse500
from ...models.user_catalog_search_match import UserCatalogSearchMatch
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    query: str,
    match: UserCatalogSearchMatch | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["query"] = query

    json_match: str | Unset = UNSET
    if not isinstance(match, Unset):
        json_match = match.value

    params["match"] = json_match

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tiktok/users/catalog/search",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    SearchTikTokUsersCatalogResponse | SearchTikTokUsersCatalogResponse429 | SearchTikTokUsersCatalogResponse500 | None
):
    if response.status_code == 200:
        response_200 = SearchTikTokUsersCatalogResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = SearchTikTokUsersCatalogResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = SearchTikTokUsersCatalogResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    SearchTikTokUsersCatalogResponse | SearchTikTokUsersCatalogResponse429 | SearchTikTokUsersCatalogResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    query: str,
    match: UserCatalogSearchMatch | Unset = UNSET,
) -> Response[
    SearchTikTokUsersCatalogResponse | SearchTikTokUsersCatalogResponse429 | SearchTikTokUsersCatalogResponse500
]:
    """Search the TikTok users catalog: every user our pipelines have recorded, matched on ONE field chosen
    by `match`: the handle (`unique_id`, the default) or the display name (`nickname`). A search never
    matches the other field.

    The match is case-insensitive and the query must be at least 3 characters. A handle search returns
    the handles that start with the query first, and fills the remaining places with handles that
    contain it anywhere. A nickname search returns nicknames that contain the query. Results are ranked
    exact match first, then prefix match, then substring match; ties go to the shorter value, then to
    the higher follower count, then to the more recently updated record. At most 10 users are returned;
    when more users than that contain the query, the ones returned are not chosen by follower count.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        query (str):
        match (UserCatalogSearchMatch | Unset): The one field a users-catalog search is matched
            against: `unique_id` (the handle, the default) or `nickname` (the display name). A search
            never matches the other field.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SearchTikTokUsersCatalogResponse | SearchTikTokUsersCatalogResponse429 | SearchTikTokUsersCatalogResponse500]
    """

    kwargs = _get_kwargs(
        query=query,
        match=match,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    query: str,
    match: UserCatalogSearchMatch | Unset = UNSET,
) -> (
    SearchTikTokUsersCatalogResponse | SearchTikTokUsersCatalogResponse429 | SearchTikTokUsersCatalogResponse500 | None
):
    """Search the TikTok users catalog: every user our pipelines have recorded, matched on ONE field chosen
    by `match`: the handle (`unique_id`, the default) or the display name (`nickname`). A search never
    matches the other field.

    The match is case-insensitive and the query must be at least 3 characters. A handle search returns
    the handles that start with the query first, and fills the remaining places with handles that
    contain it anywhere. A nickname search returns nicknames that contain the query. Results are ranked
    exact match first, then prefix match, then substring match; ties go to the shorter value, then to
    the higher follower count, then to the more recently updated record. At most 10 users are returned;
    when more users than that contain the query, the ones returned are not chosen by follower count.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        query (str):
        match (UserCatalogSearchMatch | Unset): The one field a users-catalog search is matched
            against: `unique_id` (the handle, the default) or `nickname` (the display name). A search
            never matches the other field.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SearchTikTokUsersCatalogResponse | SearchTikTokUsersCatalogResponse429 | SearchTikTokUsersCatalogResponse500
    """

    return sync_detailed(
        client=client,
        query=query,
        match=match,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    query: str,
    match: UserCatalogSearchMatch | Unset = UNSET,
) -> Response[
    SearchTikTokUsersCatalogResponse | SearchTikTokUsersCatalogResponse429 | SearchTikTokUsersCatalogResponse500
]:
    """Search the TikTok users catalog: every user our pipelines have recorded, matched on ONE field chosen
    by `match`: the handle (`unique_id`, the default) or the display name (`nickname`). A search never
    matches the other field.

    The match is case-insensitive and the query must be at least 3 characters. A handle search returns
    the handles that start with the query first, and fills the remaining places with handles that
    contain it anywhere. A nickname search returns nicknames that contain the query. Results are ranked
    exact match first, then prefix match, then substring match; ties go to the shorter value, then to
    the higher follower count, then to the more recently updated record. At most 10 users are returned;
    when more users than that contain the query, the ones returned are not chosen by follower count.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        query (str):
        match (UserCatalogSearchMatch | Unset): The one field a users-catalog search is matched
            against: `unique_id` (the handle, the default) or `nickname` (the display name). A search
            never matches the other field.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SearchTikTokUsersCatalogResponse | SearchTikTokUsersCatalogResponse429 | SearchTikTokUsersCatalogResponse500]
    """

    kwargs = _get_kwargs(
        query=query,
        match=match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    query: str,
    match: UserCatalogSearchMatch | Unset = UNSET,
) -> (
    SearchTikTokUsersCatalogResponse | SearchTikTokUsersCatalogResponse429 | SearchTikTokUsersCatalogResponse500 | None
):
    """Search the TikTok users catalog: every user our pipelines have recorded, matched on ONE field chosen
    by `match`: the handle (`unique_id`, the default) or the display name (`nickname`). A search never
    matches the other field.

    The match is case-insensitive and the query must be at least 3 characters. A handle search returns
    the handles that start with the query first, and fills the remaining places with handles that
    contain it anywhere. A nickname search returns nicknames that contain the query. Results are ranked
    exact match first, then prefix match, then substring match; ties go to the shorter value, then to
    the higher follower count, then to the more recently updated record. At most 10 users are returned;
    when more users than that contain the query, the ones returned are not chosen by follower count.

    This is a special route, it does NOT fetch data live, and therefore does not count to your
    hourly/daily rate limits.

    Args:
        query (str):
        match (UserCatalogSearchMatch | Unset): The one field a users-catalog search is matched
            against: `unique_id` (the handle, the default) or `nickname` (the display name). A search
            never matches the other field.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SearchTikTokUsersCatalogResponse | SearchTikTokUsersCatalogResponse429 | SearchTikTokUsersCatalogResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            query=query,
            match=match,
        )
    ).parsed
