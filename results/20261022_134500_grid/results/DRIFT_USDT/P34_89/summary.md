# EMA Hourly Continuation — DRIFT/USDT P34_89

**Symbol:** DRIFT/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 345 |
| net_profit_factor | 0.5435 |
| net_win_rate | 0.4348 |
| gross_profit_factor | 0.8448 |
| gross_win_rate | 0.4464 |
| sharpe_ratio | -5.2976 |
| sortino_ratio | -1.8723 |
| max_drawdown | 0.7174 |
| cagr | -0.5952 |
| net_avg_win | 56.3778 |
| net_avg_loss | -79.7926 |
| avg_hold_time_bars | 8.4087 |
| exposure | 0.2417 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
