# EMA Hourly Continuation — XRD/USDT P89_200

**Symbol:** XRD/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 171 |
| net_profit_factor | 0.4922 |
| net_win_rate | 0.4211 |
| gross_profit_factor | 0.7362 |
| gross_win_rate | 0.4269 |
| sharpe_ratio | -3.7563 |
| sortino_ratio | -0.9351 |
| max_drawdown | 0.4798 |
| cagr | -0.3597 |
| net_avg_win | 61.5178 |
| net_avg_loss | -90.8975 |
| avg_hold_time_bars | 16.1871 |
| exposure | 0.2307 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
