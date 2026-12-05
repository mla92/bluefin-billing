# bluefin-billing

A plugin that reports failed payments.

Part of the Airframe demo. This is a fictional customer of the Airframe platform.

## Operations

- `failed_payments`: count the error log lines of the payments service, by reason.

## Run it locally

```
python -m venv .venv
.venv\Scripts\activate
python tools/install_sdk.py
pip install pytest
pytest
airframe check
```

`airframe.toml` pins the SDK version. `tools/install_sdk.py` installs that version.
It uses the folder `../airframe-platform` next to this one. On GitHub it uses the
`airframe-platform` repository of the same owner.

If `airframe-platform` is private, CI needs a secret called `AIRFRAME_READ_TOKEN`.
Copilot needs the same name as an Agents secret. See the runbook in `airframe-demo-kit`.
