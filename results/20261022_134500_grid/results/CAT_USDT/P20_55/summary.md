# EMA Hourly Continuation — CAT/USDT P20_55

**Symbol:** CAT/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 573 |
| net_profit_factor | 0.4303 |
| net_win_rate | 0.4101 |
| gross_profit_factor | 0.7304 |
| gross_win_rate | 0.4276 |
| sharpe_ratio | -8.4898 |
| sortino_ratio | -3.8917 |
| max_drawdown | 0.9263 |
| cagr | -0.8470 |
| net_avg_win | 29.6855 |
| net_avg_loss | -47.9633 |
| avg_hold_time_bars | 4.8429 |
| exposure | 0.2313 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
