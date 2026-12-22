from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.retrieve_tik_tok_video_captions_response import RetrieveTikTokVideoCaptionsResponse
from ...models.retrieve_tik_tok_video_captions_response_429 import RetrieveTikTokVideoCaptionsResponse429
from ...models.retrieve_tik_tok_video_captions_response_500 import RetrieveTikTokVideoCaptionsResponse500
from ...models.retrieve_tik_tok_video_captions_x_caption_source import RetrieveTikTokVideoCaptionsXCaptionSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    video_id: str,
    *,
    redirect: bool | Unset = True,
    x_caption_source: RetrieveTikTokVideoCaptionsXCaptionSource | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_caption_source, Unset):
        headers["x-caption-source"] = str(x_caption_source)

    params: dict[str, Any] = {}

    params["redirect"] = redirect

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tiktok/videos/{video_id}/captions".format(
            video_id=quote(str(video_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | RetrieveTikTokVideoCaptionsResponse
    | RetrieveTikTokVideoCaptionsResponse429
    | RetrieveTikTokVideoCaptionsResponse500
    | None
):
    if response.status_code == 200:

        def _parse_response_200(data: object) -> Any | RetrieveTikTokVideoCaptionsResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_200_type_0 = RetrieveTikTokVideoCaptionsResponse.from_dict(data)

                return response_200_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Any | RetrieveTikTokVideoCaptionsResponse, data)

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = RetrieveTikTokVideoCaptionsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RetrieveTikTokVideoCaptionsResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any
    | RetrieveTikTokVideoCaptionsResponse
    | RetrieveTikTokVideoCaptionsResponse429
    | RetrieveTikTokVideoCaptionsResponse500
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    video_id: str,
    *,
    client: AuthenticatedClient,
    redirect: bool | Unset = True,
    x_caption_source: RetrieveTikTokVideoCaptionsXCaptionSource | Unset = UNSET,
) -> Response[
    Any
    | RetrieveTikTokVideoCaptionsResponse
    | RetrieveTikTokVideoCaptionsResponse429
    | RetrieveTikTokVideoCaptionsResponse500
]:
    """Fetch the captions of a TikTok video by its numeric video ID, in the language the video is spoken
    in. Redirects to the caption file (WebVTT) by default; with `redirect=false`, answers the captions
    parsed into their start time, end time and text, with the file's URL and language.

    Args:
        video_id (str):
        redirect (bool | Unset):  Default: True.
        x_caption_source (RetrieveTikTokVideoCaptionsXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RetrieveTikTokVideoCaptionsResponse | RetrieveTikTokVideoCaptionsResponse429 | RetrieveTikTokVideoCaptionsResponse500]
    """

    kwargs = _get_kwargs(
        video_id=video_id,
        redirect=redirect,
        x_caption_source=x_caption_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    video_id: str,
    *,
    client: AuthenticatedClient,
    redirect: bool | Unset = True,
    x_caption_source: RetrieveTikTokVideoCaptionsXCaptionSource | Unset = UNSET,
) -> (
    Any
    | RetrieveTikTokVideoCaptionsResponse
    | RetrieveTikTokVideoCaptionsResponse429
    | RetrieveTikTokVideoCaptionsResponse500
    | None
):
    """Fetch the captions of a TikTok video by its numeric video ID, in the language the video is spoken
    in. Redirects to the caption file (WebVTT) by default; with `redirect=false`, answers the captions
    parsed into their start time, end time and text, with the file's URL and language.

    Args:
        video_id (str):
        redirect (bool | Unset):  Default: True.
        x_caption_source (RetrieveTikTokVideoCaptionsXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RetrieveTikTokVideoCaptionsResponse | RetrieveTikTokVideoCaptionsResponse429 | RetrieveTikTokVideoCaptionsResponse500
    """

    return sync_detailed(
        video_id=video_id,
        client=client,
        redirect=redirect,
        x_caption_source=x_caption_source,
    ).parsed


async def asyncio_detailed(
    video_id: str,
    *,
    client: AuthenticatedClient,
    redirect: bool | Unset = True,
    x_caption_source: RetrieveTikTokVideoCaptionsXCaptionSource | Unset = UNSET,
) -> Response[
    Any
    | RetrieveTikTokVideoCaptionsResponse
    | RetrieveTikTokVideoCaptionsResponse429
    | RetrieveTikTokVideoCaptionsResponse500
]:
    """Fetch the captions of a TikTok video by its numeric video ID, in the language the video is spoken
    in. Redirects to the caption file (WebVTT) by default; with `redirect=false`, answers the captions
    parsed into their start time, end time and text, with the file's URL and language.

    Args:
        video_id (str):
        redirect (bool | Unset):  Default: True.
        x_caption_source (RetrieveTikTokVideoCaptionsXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RetrieveTikTokVideoCaptionsResponse | RetrieveTikTokVideoCaptionsResponse429 | RetrieveTikTokVideoCaptionsResponse500]
    """

    kwargs = _get_kwargs(
        video_id=video_id,
        redirect=redirect,
        x_caption_source=x_caption_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    video_id: str,
    *,
    client: AuthenticatedClient,
    redirect: bool | Unset = True,
    x_caption_source: RetrieveTikTokVideoCaptionsXCaptionSource | Unset = UNSET,
) -> (
    Any
    | RetrieveTikTokVideoCaptionsResponse
    | RetrieveTikTokVideoCaptionsResponse429
    | RetrieveTikTokVideoCaptionsResponse500
    | None
):
    """Fetch the captions of a TikTok video by its numeric video ID, in the language the video is spoken
    in. Redirects to the caption file (WebVTT) by default; with `redirect=false`, answers the captions
    parsed into their start time, end time and text, with the file's URL and language.

    Args:
        video_id (str):
        redirect (bool | Unset):  Default: True.
        x_caption_source (RetrieveTikTokVideoCaptionsXCaptionSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RetrieveTikTokVideoCaptionsResponse | RetrieveTikTokVideoCaptionsResponse429 | RetrieveTikTokVideoCaptionsResponse500
    """

    return (
        await asyncio_detailed(
            video_id=video_id,
            client=client,
            redirect=redirect,
            x_caption_source=x_caption_source,
        )
    ).parsed
