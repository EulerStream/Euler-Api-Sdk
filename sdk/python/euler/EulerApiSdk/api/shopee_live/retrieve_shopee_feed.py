from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_shopee_feed_response import RetrieveShopeeFeedResponse
from ...models.retrieve_shopee_feed_response_429 import RetrieveShopeeFeedResponse429
from ...models.retrieve_shopee_feed_response_500 import RetrieveShopeeFeedResponse500
from ...models.shopee_region import ShopeeRegion
from ...types import UNSET, Response, Unset


def _get_kwargs(
    region: ShopeeRegion,
    *,
    offset: int | Unset = UNSET,
    page_no: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["offset"] = offset

    params["page_no"] = page_no

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shopee/{region}/live/feed".format(
            region=quote(str(region), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RetrieveShopeeFeedResponse | RetrieveShopeeFeedResponse429 | RetrieveShopeeFeedResponse500 | None:
    if response.status_code == 200:
        response_200 = RetrieveShopeeFeedResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveShopeeFeedResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveShopeeFeedResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RetrieveShopeeFeedResponse | RetrieveShopeeFeedResponse429 | RetrieveShopeeFeedResponse500]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    region: ShopeeRegion,
    *,
    client: AuthenticatedClient,
    offset: int | Unset = UNSET,
    page_no: int | Unset = UNSET,
) -> Response[RetrieveShopeeFeedResponse | RetrieveShopeeFeedResponse429 | RetrieveShopeeFeedResponse500]:
    """Fetch the Shopee LIVE feed: currently live Shopee rooms with their user, room info and feed share
    links. Cached for 60 seconds.

    Args:
        region (ShopeeRegion): Two-letter marketplace code in uppercase, such as `TH` for Thailand
            or `SG` for Singapore. Use the seller's marketplace for seller and room lookups.
        offset (int | Unset):
        page_no (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveShopeeFeedResponse | RetrieveShopeeFeedResponse429 | RetrieveShopeeFeedResponse500]
    """

    kwargs = _get_kwargs(
        region=region,
        offset=offset,
        page_no=page_no,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    region: ShopeeRegion,
    *,
    client: AuthenticatedClient,
    offset: int | Unset = UNSET,
    page_no: int | Unset = UNSET,
) -> RetrieveShopeeFeedResponse | RetrieveShopeeFeedResponse429 | RetrieveShopeeFeedResponse500 | None:
    """Fetch the Shopee LIVE feed: currently live Shopee rooms with their user, room info and feed share
    links. Cached for 60 seconds.

    Args:
        region (ShopeeRegion): Two-letter marketplace code in uppercase, such as `TH` for Thailand
            or `SG` for Singapore. Use the seller's marketplace for seller and room lookups.
        offset (int | Unset):
        page_no (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveShopeeFeedResponse | RetrieveShopeeFeedResponse429 | RetrieveShopeeFeedResponse500
    """

    return sync_detailed(
        region=region,
        client=client,
        offset=offset,
        page_no=page_no,
    ).parsed


async def asyncio_detailed(
    region: ShopeeRegion,
    *,
    client: AuthenticatedClient,
    offset: int | Unset = UNSET,
    page_no: int | Unset = UNSET,
) -> Response[RetrieveShopeeFeedResponse | RetrieveShopeeFeedResponse429 | RetrieveShopeeFeedResponse500]:
    """Fetch the Shopee LIVE feed: currently live Shopee rooms with their user, room info and feed share
    links. Cached for 60 seconds.

    Args:
        region (ShopeeRegion): Two-letter marketplace code in uppercase, such as `TH` for Thailand
            or `SG` for Singapore. Use the seller's marketplace for seller and room lookups.
        offset (int | Unset):
        page_no (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveShopeeFeedResponse | RetrieveShopeeFeedResponse429 | RetrieveShopeeFeedResponse500]
    """

    kwargs = _get_kwargs(
        region=region,
        offset=offset,
        page_no=page_no,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    region: ShopeeRegion,
    *,
    client: AuthenticatedClient,
    offset: int | Unset = UNSET,
    page_no: int | Unset = UNSET,
) -> RetrieveShopeeFeedResponse | RetrieveShopeeFeedResponse429 | RetrieveShopeeFeedResponse500 | None:
    """Fetch the Shopee LIVE feed: currently live Shopee rooms with their user, room info and feed share
    links. Cached for 60 seconds.

    Args:
        region (ShopeeRegion): Two-letter marketplace code in uppercase, such as `TH` for Thailand
            or `SG` for Singapore. Use the seller's marketplace for seller and room lookups.
        offset (int | Unset):
        page_no (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveShopeeFeedResponse | RetrieveShopeeFeedResponse429 | RetrieveShopeeFeedResponse500
    """

    return (
        await asyncio_detailed(
            region=region,
            client=client,
            offset=offset,
            page_no=page_no,
        )
    ).parsed
