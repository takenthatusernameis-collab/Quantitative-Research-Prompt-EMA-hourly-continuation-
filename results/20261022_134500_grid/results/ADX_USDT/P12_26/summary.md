# EMA Hourly Continuation — ADX/USDT P12_26

**Symbol:** ADX/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 579 |
| net_profit_factor | 0.2692 |
| net_win_rate | 0.3800 |
| gross_profit_factor | 0.7671 |
| gross_win_rate | 0.4352 |
| sharpe_ratio | -12.3889 |
| sortino_ratio | -5.7931 |
| max_drawdown | 0.9855 |
| cagr | -0.9527 |
| net_avg_win | 16.4856 |
| net_avg_loss | -37.5315 |
| avg_hold_time_bars | 3.7358 |
| exposure | 0.1802 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
