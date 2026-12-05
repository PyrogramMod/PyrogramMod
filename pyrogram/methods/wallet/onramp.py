#  Pyrogram - Telegram MTProto API Client Library for Python
#  Copyright (C) 2017-present Dan <https://github.com/delivrance>
#
#  This file is part of Pyrogram.
#
#  Pyrogram is free software: you can redistribute it and/or modify
#  it under the terms of the GNU Lesser General Public License as published
#  by the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  Pyrogram is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU Lesser General Public License for more details.
#
#  You should have received a copy of the GNU Lesser General Public License
#  along with Pyrogram.  If not, see <http://www.gnu.org/licenses/>.

from typing import Dict, List, Optional

import pyrogram
from pyrogram import raw, types


class Onramp:
    async def get_onramp_providers(
        self: "pyrogram.Client",
        crypto_currency: Optional[str] = None
    ) -> List["types.OnrampProvider"]:
        """Get the providers to buy crypto currency.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            crypto_currency (``str``, *optional*):
                Only providers that sell this crypto currency, e.g. ``"TON"``.

        Returns:
            List of :obj:`~pyrogram.types.OnrampProvider`: The providers.

        Example:
            .. code-block:: python

                for p in await app.get_onramp_providers("TON"):
                    print(p.id, p.name)
        """
        r = await self.invoke(raw.functions.payments.GetOnrampProviders(crypto_currency=crypto_currency))

        return types.List(types.OnrampProvider._parse(p) for p in r)

    async def get_onramp_availability(
        self: "pyrogram.Client",
        provider: str,
        crypto_currency: str,
        base_currency: Optional[str] = None
    ) -> "types.OnrampAvailability":
        """Check whether a provider can be used.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            provider (``str``):
                Identifier of the provider.

            crypto_currency (``str``):
                Crypto currency to buy, e.g. ``"TON"``.

            base_currency (``str``, *optional*):
                Currency to pay with, e.g. ``"USD"``.

        Returns:
            :obj:`~pyrogram.types.OnrampAvailability`: The availability.

        Example:
            .. code-block:: python

                a = await app.get_onramp_availability("provider", "TON")
                print(a.is_allowed)
        """
        r = await self.invoke(
            raw.functions.payments.GetOnrampAvailability(
                provider=provider,
                crypto_currency=crypto_currency,
                base_currency=base_currency
            )
        )

        return types.OnrampAvailability._parse(r)

    async def get_onramp_base_currencies(
        self: "pyrogram.Client",
        provider: str,
        crypto_currency: str
    ) -> List[str]:
        """Get the currencies a provider accepts.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            provider (``str``):
                Identifier of the provider.

            crypto_currency (``str``):
                Crypto currency to buy, e.g. ``"TON"``.

        Returns:
            List of ``str``: The currency codes.

        Example:
            .. code-block:: python

                print(await app.get_onramp_base_currencies("provider", "TON"))
        """
        return await self.invoke(
            raw.functions.payments.GetOnrampBaseCurrencies(provider=provider, crypto_currency=crypto_currency)
        )

    async def get_onramp_limits(
        self: "pyrogram.Client",
        provider: str,
        crypto_currency: str,
        base_currency: str,
        payment_method: Optional[str] = None
    ) -> "types.OnrampLimits":
        """Get the limits of a provider.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            provider (``str``):
                Identifier of the provider.

            crypto_currency (``str``):
                Crypto currency to buy, e.g. ``"TON"``.

            base_currency (``str``):
                Currency to pay with, e.g. ``"USD"``.

            payment_method (``str``, *optional*):
                Payment method.

        Returns:
            :obj:`~pyrogram.types.OnrampLimits`: The limits.

        Example:
            .. code-block:: python

                limits = await app.get_onramp_limits("provider", "TON", "USD")
        """
        r = await self.invoke(
            raw.functions.payments.GetOnrampLimits(
                provider=provider,
                crypto_currency=crypto_currency,
                base_currency=base_currency,
                payment_method=payment_method
            )
        )

        return types.OnrampLimits._parse(r)

    async def get_onramp_quote(
        self: "pyrogram.Client",
        provider: str,
        crypto_currency: str,
        base_currency: str,
        base_amount: Optional[str] = None,
        crypto_amount: Optional[str] = None,
        payment_method: Optional[str] = None
    ) -> "types.OnrampQuote":
        """Get a quote to buy crypto currency.

        Pass either *base_amount* or *crypto_amount*.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            provider (``str``):
                Identifier of the provider.

            crypto_currency (``str``):
                Crypto currency to buy, e.g. ``"TON"``.

            base_currency (``str``):
                Currency to pay with, e.g. ``"USD"``.

            base_amount (``str``, *optional*):
                Amount to pay, as a decimal string.

            crypto_amount (``str``, *optional*):
                Amount to buy, as a decimal string.

            payment_method (``str``, *optional*):
                Payment method.

        Returns:
            :obj:`~pyrogram.types.OnrampQuote`: The quote.

        Example:
            .. code-block:: python

                quote = await app.get_onramp_quote("provider", "TON", "USD", base_amount="50")
        """
        r = await self.invoke(
            raw.functions.payments.GetOnrampQuote(
                provider=provider,
                crypto_currency=crypto_currency,
                base_currency=base_currency,
                base_amount=base_amount,
                crypto_amount=crypto_amount,
                payment_method=payment_method
            )
        )

        return types.OnrampQuote._parse(r)

    async def create_onramp_session(
        self: "pyrogram.Client",
        provider: str,
        crypto_currency: str,
        address: str,
        payment_method: Optional[str] = None,
        base_currency: Optional[str] = None,
        base_amount: Optional[str] = None,
        crypto_amount: Optional[str] = None,
        memo: Optional[str] = None,
        theme: Optional[str] = None,
        success_return_url: Optional[str] = None,
        fail_return_url: Optional[str] = None
    ) -> "types.OnrampSession":
        """Start a session to buy crypto currency.

        .. include:: /_includes/usable-by/users.rst

        Parameters:
            provider (``str``):
                Identifier of the provider.

            crypto_currency (``str``):
                Crypto currency to buy, e.g. ``"TON"``.

            address (``str``):
                Address that receives the crypto currency.

            payment_method (``str``, *optional*):
                Payment method.

            base_currency (``str``, *optional*):
                Currency to pay with, e.g. ``"USD"``.

            base_amount (``str``, *optional*):
                Amount to pay, as a decimal string.

            crypto_amount (``str``, *optional*):
                Amount to buy, as a decimal string.

            memo (``str``, *optional*):
                Memo of the transfer.

            theme (``str``, *optional*):
                Theme of the payment page.

            success_return_url (``str``, *optional*):
                Where to send the user after a successful payment.

            fail_return_url (``str``, *optional*):
                Where to send the user after a failed payment.

        Returns:
            :obj:`~pyrogram.types.OnrampSession`: The session. Open its ``url`` to pay.

        Example:
            .. code-block:: python

                s = await app.create_onramp_session("provider", "TON", address, base_currency="USD", base_amount="50")
                print(s.url)
        """
        r = await self.invoke(
            raw.functions.payments.CreateOnrampSession(
                provider=provider,
                crypto_currency=crypto_currency,
                address=address,
                payment_method=payment_method,
                base_currency=base_currency,
                base_amount=base_amount,
                memo=memo,
                theme=theme,
                success_return_url=success_return_url,
                fail_return_url=fail_return_url,
                crypto_amount=crypto_amount
            )
        )

        return types.OnrampSession._parse(r)

    async def get_currency_rates(
        self: "pyrogram.Client"
    ) -> Dict[str, float]:
        """Get the exchange rates of the currencies.

        .. include:: /_includes/usable-by/users.rst

        Returns:
            ``dict``: Rate of each currency code.

        Example:
            .. code-block:: python

                rates = await app.get_currency_rates()
                print(rates["USD"])
        """
        r = await self.invoke(raw.functions.payments.GetCurrencyRates())

        return {c.currency: c.rate for c in r.rates}
