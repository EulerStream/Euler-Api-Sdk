from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.resolve_tik_tok_short_link_metadata_response import ResolveTikTokShortLinkMetadataResponse
from ...models.resolve_tik_tok_short_link_metadata_response_429 import ResolveTikTokShortLinkMetadataResponse429
from ...models.resolve_tik_tok_short_link_metadata_response_500 import ResolveTikTokShortLinkMetadataResponse500
from ...types import UNSET, Response


def _get_kwargs(
    *,
    url_query: str,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["url"] = url_query

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/links/resolve/metadata",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ResolveTikTokShortLinkMetadataResponse
    | ResolveTikTokShortLinkMetadataResponse429
    | ResolveTikTokShortLinkMetadataResponse500
    | None
):
    if response.status_code == 200:
        response_200 = ResolveTikTokShortLinkMetadataResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = ResolveTikTokShortLinkMetadataResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ResolveTikTokShortLinkMetadataResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    ResolveTikTokShortLinkMetadataResponse
    | ResolveTikTokShortLinkMetadataResponse429
    | ResolveTikTokShortLinkMetadataResponse500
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
    url_query: str,
) -> Response[
    ResolveTikTokShortLinkMetadataResponse
    | ResolveTikTokShortLinkMetadataResponse429
    | ResolveTikTokShortLinkMetadataResponse500
]:
    """Resolve the share metadata behind a TikTok short link, such as a vm.tiktok.com or vt.tiktok.com
    share link: who generated the link (their numeric user ID and sec_uid), the video it was made for,
    when it was shared, and the sharer's device, language, region and share source. The metadata belongs
    to the account that made the link, not to the video's author. Free: no API key is required.

    Args:
        url_query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ResolveTikTokShortLinkMetadataResponse | ResolveTikTokShortLinkMetadataResponse429 | ResolveTikTokShortLinkMetadataResponse500]
    """

    kwargs = _get_kwargs(
        url_query=url_query,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    url_query: str,
) -> (
    ResolveTikTokShortLinkMetadataResponse
    | ResolveTikTokShortLinkMetadataResponse429
    | ResolveTikTokShortLinkMetadataResponse500
    | None
):
    """Resolve the share metadata behind a TikTok short link, such as a vm.tiktok.com or vt.tiktok.com
    share link: who generated the link (their numeric user ID and sec_uid), the video it was made for,
    when it was shared, and the sharer's device, language, region and share source. The metadata belongs
    to the account that made the link, not to the video's author. Free: no API key is required.

    Args:
        url_query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ResolveTikTokShortLinkMetadataResponse | ResolveTikTokShortLinkMetadataResponse429 | ResolveTikTokShortLinkMetadataResponse500
    """

    return sync_detailed(
        client=client,
        url_query=url_query,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    url_query: str,
) -> Response[
    ResolveTikTokShortLinkMetadataResponse
    | ResolveTikTokShortLinkMetadataResponse429
    | ResolveTikTokShortLinkMetadataResponse500
]:
    """Resolve the share metadata behind a TikTok short link, such as a vm.tiktok.com or vt.tiktok.com
    share link: who generated the link (their numeric user ID and sec_uid), the video it was made for,
    when it was shared, and the sharer's device, language, region and share source. The metadata belongs
    to the account that made the link, not to the video's author. Free: no API key is required.

    Args:
        url_query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ResolveTikTokShortLinkMetadataResponse | ResolveTikTokShortLinkMetadataResponse429 | ResolveTikTokShortLinkMetadataResponse500]
    """

    kwargs = _get_kwargs(
        url_query=url_query,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    url_query: str,
) -> (
    ResolveTikTokShortLinkMetadataResponse
    | ResolveTikTokShortLinkMetadataResponse429
    | ResolveTikTokShortLinkMetadataResponse500
    | None
):
    """Resolve the share metadata behind a TikTok short link, such as a vm.tiktok.com or vt.tiktok.com
    share link: who generated the link (their numeric user ID and sec_uid), the video it was made for,
    when it was shared, and the sharer's device, language, region and share source. The metadata belongs
    to the account that made the link, not to the video's author. Free: no API key is required.

    Args:
        url_query (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ResolveTikTokShortLinkMetadataResponse | ResolveTikTokShortLinkMetadataResponse429 | ResolveTikTokShortLinkMetadataResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            url_query=url_query,
        )
    ).parsed
