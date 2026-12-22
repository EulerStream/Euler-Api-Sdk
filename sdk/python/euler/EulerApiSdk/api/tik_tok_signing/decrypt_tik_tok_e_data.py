from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.decrypt_e_data_body import DecryptEDataBody
from ...models.decrypt_e_data_response import DecryptEDataResponse
from ...models.decrypt_tik_tok_e_data_response_429 import DecryptTikTokEDataResponse429
from ...models.decrypt_tik_tok_e_data_response_500 import DecryptTikTokEDataResponse500
from ...types import Response


def _get_kwargs(
    *,
    body: DecryptEDataBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/tiktok/signing/decrypt/e-data",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DecryptEDataResponse | DecryptTikTokEDataResponse429 | DecryptTikTokEDataResponse500 | None:
    if response.status_code == 200:
        response_200 = DecryptEDataResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = DecryptTikTokEDataResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = DecryptTikTokEDataResponse500.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DecryptEDataResponse | DecryptTikTokEDataResponse429 | DecryptTikTokEDataResponse500]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: DecryptEDataBody,
) -> Response[DecryptEDataResponse | DecryptTikTokEDataResponse429 | DecryptTikTokEDataResponse500]:
    """Decrypt a TikTok captcha `edata` payload into the JSON object it carries.

    Args:
        body (DecryptEDataBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DecryptEDataResponse | DecryptTikTokEDataResponse429 | DecryptTikTokEDataResponse500]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: DecryptEDataBody,
) -> DecryptEDataResponse | DecryptTikTokEDataResponse429 | DecryptTikTokEDataResponse500 | None:
    """Decrypt a TikTok captcha `edata` payload into the JSON object it carries.

    Args:
        body (DecryptEDataBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DecryptEDataResponse | DecryptTikTokEDataResponse429 | DecryptTikTokEDataResponse500
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: DecryptEDataBody,
) -> Response[DecryptEDataResponse | DecryptTikTokEDataResponse429 | DecryptTikTokEDataResponse500]:
    """Decrypt a TikTok captcha `edata` payload into the JSON object it carries.

    Args:
        body (DecryptEDataBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DecryptEDataResponse | DecryptTikTokEDataResponse429 | DecryptTikTokEDataResponse500]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: DecryptEDataBody,
) -> DecryptEDataResponse | DecryptTikTokEDataResponse429 | DecryptTikTokEDataResponse500 | None:
    """Decrypt a TikTok captcha `edata` payload into the JSON object it carries.

    Args:
        body (DecryptEDataBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DecryptEDataResponse | DecryptTikTokEDataResponse429 | DecryptTikTokEDataResponse500
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
