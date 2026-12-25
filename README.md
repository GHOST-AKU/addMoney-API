# addMoney API

A minimalist API for programming the universe to give you money. Reality synchronization is not guaranteed.

**License: Artistic-2.0 + NAA-1.0 (source-available).** See the [licensing notice](NOTICE).

```python
from universe.finance import addMoney

addMoney(100000000)
```

## Universe API

`finance.universe` is the conceptual native interface of the universe.
The [Universe Gateway](https://financeuniverse.ghost-aku-ai.workers.dev/) connects it to the human Internet.

```sh
curl -X POST https://financeuniverse.ghost-aku-ai.workers.dev/addMoney/100000000
```

```json
100000000
```

The Python SDK uses this gateway by default. Run it from the repository root; no third-party dependencies are required.

The public gateway runs the stateless [Cloudflare Worker](worker.js) and accepts non-negative integer amounts.

## Local universe

Run `python api.py` in one terminal. In another:

```sh
curl -X POST http://127.0.0.1:8000/addMoney/100000000
```

Or use the Python SDK from the repository root:

```sh
UNIVERSE_FINANCE_URL=http://127.0.0.1:8000 python -c 'from universe.finance import addMoney; print(addMoney(100000000))'
```

## Known issues

Reality does not always reflect the returned value.

This is conceptual art. No real money is transferred or created. `finance.universe` is a fictional endpoint, not a public DNS service.

## License

The project material covered by the [licensing notice](NOTICE) is licensed under the [Artistic License 2.0](LICENSE), subject to the [No Anthropic Addendum v1.0 (NAA-1.0)](LICENSE-NAA). The two texts must be read together; the Addendum controls in case of conflict to the extent permitted by applicable law. The combination is not an OSI-approved open-source license. Existing independent grants remain unaffected.

The addendum document itself is distributed under [MITNC-1.0](LICENSE-NAA-TEXT); see [NOTICE-NAA](NOTICE-NAA) for its attribution.
