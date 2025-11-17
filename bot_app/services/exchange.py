from __future__ import annotations

from dataclasses import dataclass

import aiohttp


@dataclass(slots=True)
class ExchangeRates:
    usd_to_rub: float
    eur_to_rub: float


class ExchangeRateService:
    def __init__(self, api_url_template: str, api_key: str | None, base_currency: str):
        self._api_url_template = api_url_template
        self._api_key = api_key
        self._base_currency = base_currency

    async def fetch_rates(self) -> ExchangeRates:
        if not self._api_key:
            raise RuntimeError("Exchange rate API key is not configured")

        url = self._api_url_template.format(
            api_key=self._api_key,
            base=self._base_currency,
        )
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=15) as response:
                data = await response.json()
                if response.status != 200:
                    raise RuntimeError(data.get("error-type", "Unknown error"))

        conversion = data["conversion_rates"]
        usd_to_rub = conversion["RUB"]
        eur_per_usd = conversion["EUR"]
        eur_to_rub = usd_to_rub / eur_per_usd if eur_per_usd else 0
        return ExchangeRates(usd_to_rub=usd_to_rub, eur_to_rub=eur_to_rub)

