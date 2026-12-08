# EMA Hourly Continuation — ACT/USDT P12_100

**Symbol:** ACT/USDT  |  **P_fast:** 12  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 279 |
| net_profit_factor | 0.6470 |
| net_win_rate | 0.4516 |
| gross_profit_factor | 0.8285 |
| gross_win_rate | 0.4516 |
| sharpe_ratio | -3.1243 |
| sortino_ratio | -0.9932 |
| max_drawdown | 0.4893 |
| cagr | -0.3745 |
| net_avg_win | 68.9837 |
| net_avg_loss | -87.8015 |
| avg_hold_time_bars | 25.8100 |
| exposure | 0.6001 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
