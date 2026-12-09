# EMA Hourly Continuation — POLS/USDT P12_55

**Symbol:** POLS/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 659 |
| net_profit_factor | 0.3585 |
| net_win_rate | 0.3293 |
| gross_profit_factor | 0.6212 |
| gross_win_rate | 0.3445 |
| sharpe_ratio | -11.8626 |
| sortino_ratio | -5.8323 |
| max_drawdown | 0.9797 |
| cagr | -0.9393 |
| net_avg_win | 25.1959 |
| net_avg_loss | -34.5066 |
| avg_hold_time_bars | 8.1123 |
| exposure | 0.4455 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
