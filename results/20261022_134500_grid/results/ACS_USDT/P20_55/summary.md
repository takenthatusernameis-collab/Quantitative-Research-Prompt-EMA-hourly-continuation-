# EMA Hourly Continuation — ACS/USDT P20_55

**Symbol:** ACS/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 628 |
| net_profit_factor | 0.2494 |
| net_win_rate | 0.3232 |
| gross_profit_factor | 0.4989 |
| gross_win_rate | 0.3424 |
| sharpe_ratio | -13.1774 |
| sortino_ratio | -6.3095 |
| max_drawdown | 0.9885 |
| cagr | -0.9597 |
| net_avg_win | 16.1710 |
| net_avg_loss | -30.9748 |
| avg_hold_time_bars | 6.3806 |
| exposure | 0.3312 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
