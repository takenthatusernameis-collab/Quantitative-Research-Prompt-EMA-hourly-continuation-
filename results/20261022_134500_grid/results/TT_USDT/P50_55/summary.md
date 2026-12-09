# EMA Hourly Continuation — TT/USDT P50_55

**Symbol:** TT/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1072 |
| net_profit_factor | 0.1483 |
| net_win_rate | 0.2146 |
| gross_profit_factor | 0.5653 |
| gross_win_rate | 0.2612 |
| sharpe_ratio | -17.6479 |
| sortino_ratio | -8.5316 |
| max_drawdown | 1.0000 |
| cagr | -0.9900 |
| net_avg_win | 7.5713 |
| net_avg_loss | -13.9445 |
| avg_hold_time_bars | 3.5373 |
| exposure | 0.1716 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
