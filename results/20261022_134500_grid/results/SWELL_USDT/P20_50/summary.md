# EMA Hourly Continuation — SWELL/USDT P20_50

**Symbol:** SWELL/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 550 |
| net_profit_factor | 0.5065 |
| net_win_rate | 0.4164 |
| gross_profit_factor | 0.8994 |
| gross_win_rate | 0.4364 |
| sharpe_ratio | -7.9919 |
| sortino_ratio | -3.5755 |
| max_drawdown | 0.9186 |
| cagr | -0.8240 |
| net_avg_win | 40.6662 |
| net_avg_loss | -57.2803 |
| avg_hold_time_bars | 5.6182 |
| exposure | 0.2575 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
