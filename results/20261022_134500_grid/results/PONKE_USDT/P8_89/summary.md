# EMA Hourly Continuation — PONKE/USDT P8_89

**Symbol:** PONKE/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 436 |
| net_profit_factor | 0.5511 |
| net_win_rate | 0.4083 |
| gross_profit_factor | 0.7828 |
| gross_win_rate | 0.4128 |
| sharpe_ratio | -6.1688 |
| sortino_ratio | -2.4438 |
| max_drawdown | 0.8001 |
| cagr | -0.6858 |
| net_avg_win | 55.0276 |
| net_avg_loss | -68.8876 |
| avg_hold_time_bars | 18.6216 |
| exposure | 0.6711 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
