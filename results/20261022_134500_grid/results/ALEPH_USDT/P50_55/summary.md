# EMA Hourly Continuation — ALEPH/USDT P50_55

**Symbol:** ALEPH/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 351 |
| net_profit_factor | 0.1630 |
| net_win_rate | 0.3077 |
| gross_profit_factor | 0.6000 |
| gross_win_rate | 0.3932 |
| sharpe_ratio | -11.9657 |
| sortino_ratio | -4.4931 |
| max_drawdown | 0.9678 |
| cagr | -0.9180 |
| net_avg_win | 17.4411 |
| net_avg_loss | -47.5662 |
| avg_hold_time_bars | 3.6467 |
| exposure | 0.1067 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
