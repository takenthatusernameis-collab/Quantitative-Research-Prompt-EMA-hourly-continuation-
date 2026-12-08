# EMA Hourly Continuation — ELA/USDT P12_20

**Symbol:** ELA/USDT  |  **P_fast:** 12  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 846 |
| net_profit_factor | 0.2481 |
| net_win_rate | 0.3345 |
| gross_profit_factor | 0.5873 |
| gross_win_rate | 0.3723 |
| sharpe_ratio | -16.4315 |
| sortino_ratio | -9.2767 |
| max_drawdown | 0.9987 |
| cagr | -0.9922 |
| net_avg_win | 11.6461 |
| net_avg_loss | -23.5931 |
| avg_hold_time_bars | 3.0296 |
| exposure | 0.2136 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
