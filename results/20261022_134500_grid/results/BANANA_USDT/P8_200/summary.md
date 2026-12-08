# EMA Hourly Continuation — BANANA/USDT P8_200

**Symbol:** BANANA/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 196 |
| net_profit_factor | 0.7560 |
| net_win_rate | 0.5051 |
| gross_profit_factor | 1.0693 |
| gross_win_rate | 0.5204 |
| sharpe_ratio | -1.6122 |
| sortino_ratio | -0.4304 |
| max_drawdown | 0.2992 |
| cagr | -0.1866 |
| net_avg_win | 77.6369 |
| net_avg_loss | -104.8177 |
| avg_hold_time_bars | 49.7908 |
| exposure | 0.8067 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
