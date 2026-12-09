# EMA Hourly Continuation — MAPO/USDT P8_55

**Symbol:** MAPO/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 357 |
| net_profit_factor | 0.2445 |
| net_win_rate | 0.3305 |
| gross_profit_factor | 0.7999 |
| gross_win_rate | 0.3866 |
| sharpe_ratio | -10.9628 |
| sortino_ratio | -4.0414 |
| max_drawdown | 0.9566 |
| cagr | -0.8960 |
| net_avg_win | 26.1943 |
| net_avg_loss | -52.8890 |
| avg_hold_time_bars | 21.8796 |
| exposure | 0.6509 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
