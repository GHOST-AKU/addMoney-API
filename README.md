# addMoney API

A minimalist API for programming the universe to give you money. Reality synchronization is not guaranteed.

```python
from universe.finance import addMoney

addMoney(100000000)
```

## Universe API

```sh
curl -X POST https://finance.universe/addMoney/100000000
```

```json
100000000
```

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

This is conceptual art. No real money is transferred or created. `finance.universe` is a fictional endpoint, not a deployed public DNS service.
