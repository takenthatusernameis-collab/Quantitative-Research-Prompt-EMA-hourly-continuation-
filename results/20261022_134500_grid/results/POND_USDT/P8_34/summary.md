# EMA Hourly Continuation — POND/USDT P8_34

**Symbol:** POND/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 793 |
| net_profit_factor | 0.3501 |
| net_win_rate | 0.3443 |
| gross_profit_factor | 0.7178 |
| gross_win_rate | 0.3619 |
| sharpe_ratio | -12.9229 |
| sortino_ratio | -6.9283 |
| max_drawdown | 0.9907 |
| cagr | -0.9669 |
| net_avg_win | 19.5480 |
| net_avg_loss | -29.3133 |
| avg_hold_time_bars | 5.7314 |
| exposure | 0.3787 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
