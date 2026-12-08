# EMA Hourly Continuation — CVC/USDT P12_144

**Symbol:** CVC/USDT  |  **P_fast:** 12  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 225 |
| net_profit_factor | 0.6506 |
| net_win_rate | 0.4889 |
| gross_profit_factor | 0.9817 |
| gross_win_rate | 0.5022 |
| sharpe_ratio | -2.4975 |
| sortino_ratio | -0.7083 |
| max_drawdown | 0.3922 |
| cagr | -0.2909 |
| net_avg_win | 63.5640 |
| net_avg_loss | -93.4568 |
| avg_hold_time_bars | 34.0044 |
| exposure | 0.6376 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
