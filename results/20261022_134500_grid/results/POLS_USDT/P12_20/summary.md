# EMA Hourly Continuation — POLS/USDT P12_20

**Symbol:** POLS/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 866 |
| net_profit_factor | 0.2394 |
| net_win_rate | 0.2956 |
| gross_profit_factor | 0.5860 |
| gross_win_rate | 0.3303 |
| sharpe_ratio | -17.4628 |
| sortino_ratio | -10.0405 |
| max_drawdown | 0.9991 |
| cagr | -0.9937 |
| net_avg_win | 12.2855 |
| net_avg_loss | -21.5335 |
| avg_hold_time_bars | 3.8857 |
| exposure | 0.2804 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
