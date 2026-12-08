# EMA Hourly Continuation — POND/USDT P26_50

**Symbol:** POND/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 582 |
| net_profit_factor | 0.3039 |
| net_win_rate | 0.3351 |
| gross_profit_factor | 0.6543 |
| gross_win_rate | 0.3557 |
| sharpe_ratio | -11.8333 |
| sortino_ratio | -5.4748 |
| max_drawdown | 0.9767 |
| cagr | -0.9350 |
| net_avg_win | 21.8558 |
| net_avg_loss | -36.2417 |
| avg_hold_time_bars | 4.0533 |
| exposure | 0.1966 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
