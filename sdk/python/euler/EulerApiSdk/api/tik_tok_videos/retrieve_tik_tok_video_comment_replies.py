from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_video_comment_replies_response import RetrieveTikTokVideoCommentRepliesResponse
from ...models.retrieve_tik_tok_video_comment_replies_response_429 import RetrieveTikTokVideoCommentRepliesResponse429
from ...models.retrieve_tik_tok_video_comment_replies_response_500 import RetrieveTikTokVideoCommentRepliesResponse500
from ...models.route_image_source import RouteImageSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    video_id: str,
    comment_id: str,
    *,
    cursor: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_image_source, Unset):
        headers["x-image-source"] = str(x_image_source)

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/videos/{video_id}/comments/{comment_id}/replies".format(
            video_id=quote(str(video_id), safe=""),
            comment_id=quote(str(comment_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    RetrieveTikTokVideoCommentRepliesResponse
    | RetrieveTikTokVideoCommentRepliesResponse429
    | RetrieveTikTokVideoCommentRepliesResponse500
    | None
):
    if response.status_code == 200:
        response_200 = RetrieveTikTokVideoCommentRepliesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokVideoCommentRepliesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokVideoCommentRepliesResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    RetrieveTikTokVideoCommentRepliesResponse
    | RetrieveTikTokVideoCommentRepliesResponse429
    | RetrieveTikTokVideoCommentRepliesResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    video_id: str,
    comment_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokVideoCommentRepliesResponse
    | RetrieveTikTokVideoCommentRepliesResponse429
    | RetrieveTikTokVideoCommentRepliesResponse500
]:
    """Retrieve the replies to a comment on a TikTok video. Omit `cursor` for the first page; while
    `has_more` is true, pass the returned `cursor` back for the next. Requires the Business plan.

    Args:
        video_id (str):
        comment_id (str):
        cursor (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokVideoCommentRepliesResponse | RetrieveTikTokVideoCommentRepliesResponse429 | RetrieveTikTokVideoCommentRepliesResponse500]
    """

    kwargs = _get_kwargs(
        video_id=video_id,
        comment_id=comment_id,
        cursor=cursor,
        x_image_source=x_image_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    video_id: str,
    comment_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> (
    RetrieveTikTokVideoCommentRepliesResponse
    | RetrieveTikTokVideoCommentRepliesResponse429
    | RetrieveTikTokVideoCommentRepliesResponse500
    | None
):
    """Retrieve the replies to a comment on a TikTok video. Omit `cursor` for the first page; while
    `has_more` is true, pass the returned `cursor` back for the next. Requires the Business plan.

    Args:
        video_id (str):
        comment_id (str):
        cursor (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokVideoCommentRepliesResponse | RetrieveTikTokVideoCommentRepliesResponse429 | RetrieveTikTokVideoCommentRepliesResponse500
    """

    return sync_detailed(
        video_id=video_id,
        comment_id=comment_id,
        client=client,
        cursor=cursor,
        x_image_source=x_image_source,
    ).parsed


async def asyncio_detailed(
    video_id: str,
    comment_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> Response[
    RetrieveTikTokVideoCommentRepliesResponse
    | RetrieveTikTokVideoCommentRepliesResponse429
    | RetrieveTikTokVideoCommentRepliesResponse500
]:
    """Retrieve the replies to a comment on a TikTok video. Omit `cursor` for the first page; while
    `has_more` is true, pass the returned `cursor` back for the next. Requires the Business plan.

    Args:
        video_id (str):
        comment_id (str):
        cursor (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RetrieveTikTokVideoCommentRepliesResponse | RetrieveTikTokVideoCommentRepliesResponse429 | RetrieveTikTokVideoCommentRepliesResponse500]
    """

    kwargs = _get_kwargs(
        video_id=video_id,
        comment_id=comment_id,
        cursor=cursor,
        x_image_source=x_image_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    video_id: str,
    comment_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    x_image_source: RouteImageSource | Unset = UNSET,
) -> (
    RetrieveTikTokVideoCommentRepliesResponse
    | RetrieveTikTokVideoCommentRepliesResponse429
    | RetrieveTikTokVideoCommentRepliesResponse500
    | None
):
    """Retrieve the replies to a comment on a TikTok video. Omit `cursor` for the first page; while
    `has_more` is true, pass the returned `cursor` back for the next. Requires the Business plan.

    Args:
        video_id (str):
        comment_id (str):
        cursor (str | Unset):
        x_image_source (RouteImageSource | Unset): Where a scraped image URL should be served
            from. Selected per-request via the `x-image-source` header. Defaults to {@link
            RouteImageSource.ORIGIN}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RetrieveTikTokVideoCommentRepliesResponse | RetrieveTikTokVideoCommentRepliesResponse429 | RetrieveTikTokVideoCommentRepliesResponse500
    """

    return (
        await asyncio_detailed(
            video_id=video_id,
            comment_id=comment_id,
            client=client,
            cursor=cursor,
            x_image_source=x_image_source,
        )
    ).parsed
