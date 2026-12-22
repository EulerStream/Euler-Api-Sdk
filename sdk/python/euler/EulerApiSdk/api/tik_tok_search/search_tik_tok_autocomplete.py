from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.route_image_source import RouteImageSource
from ...models.search_tik_tok_autocomplete_response import SearchTikTokAutocompleteResponse
from ...models.search_tik_tok_autocomplete_response_429 import SearchTikTokAutocompleteResponse429
from ...models.search_tik_tok_autocomplete_response_500 import SearchTikTokAutocompleteResponse500
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    keyword: str,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_image_source, Unset):
        headers["x-image-source"] = str(x_image_source)

    params: dict[str, Any] = {}

    params["keyword"] = keyword

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/search/autocomplete",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    SearchTikTokAutocompleteResponse | SearchTikTokAutocompleteResponse429 | SearchTikTokAutocompleteResponse500 | None
):
    if response.status_code == 200:
        response_200 = SearchTikTokAutocompleteResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = SearchTikTokAutocompleteResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = SearchTikTokAutocompleteResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    SearchTikTokAutocompleteResponse | SearchTikTokAutocompleteResponse429 | SearchTikTokAutocompleteResponse500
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
    keyword: str,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[
    SearchTikTokAutocompleteResponse | SearchTikTokAutocompleteResponse429 | SearchTikTokAutocompleteResponse500
]:
    """Retrieve TikTok's search suggestions for a partial keyword. Requires the Business plan.

    Args:
        keyword (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SearchTikTokAutocompleteResponse | SearchTikTokAutocompleteResponse429 | SearchTikTokAutocompleteResponse500]
    """

    kwargs = _get_kwargs(
        keyword=keyword,
        x_image_source=x_image_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    keyword: str,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> (
    SearchTikTokAutocompleteResponse | SearchTikTokAutocompleteResponse429 | SearchTikTokAutocompleteResponse500 | None
):
    """Retrieve TikTok's search suggestions for a partial keyword. Requires the Business plan.

    Args:
        keyword (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SearchTikTokAutocompleteResponse | SearchTikTokAutocompleteResponse429 | SearchTikTokAutocompleteResponse500
    """

    return sync_detailed(
        client=client,
        keyword=keyword,
        x_image_source=x_image_source,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    keyword: str,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[
    SearchTikTokAutocompleteResponse | SearchTikTokAutocompleteResponse429 | SearchTikTokAutocompleteResponse500
]:
    """Retrieve TikTok's search suggestions for a partial keyword. Requires the Business plan.

    Args:
        keyword (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SearchTikTokAutocompleteResponse | SearchTikTokAutocompleteResponse429 | SearchTikTokAutocompleteResponse500]
    """

    kwargs = _get_kwargs(
        keyword=keyword,
        x_image_source=x_image_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    keyword: str,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> (
    SearchTikTokAutocompleteResponse | SearchTikTokAutocompleteResponse429 | SearchTikTokAutocompleteResponse500 | None
):
    """Retrieve TikTok's search suggestions for a partial keyword. Requires the Business plan.

    Args:
        keyword (str):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SearchTikTokAutocompleteResponse | SearchTikTokAutocompleteResponse429 | SearchTikTokAutocompleteResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            keyword=keyword,
            x_image_source=x_image_source,
        )
    ).parsed
