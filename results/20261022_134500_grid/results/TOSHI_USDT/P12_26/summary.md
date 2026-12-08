# EMA Hourly Continuation — TOSHI/USDT P12_26

**Symbol:** TOSHI/USDT  |  **P_fast:** 12  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 778 |
| net_profit_factor | 0.4088 |
| net_win_rate | 0.4229 |
| gross_profit_factor | 0.7820 |
| gross_win_rate | 0.4486 |
| sharpe_ratio | -10.8753 |
| sortino_ratio | -5.7611 |
| max_drawdown | 0.9821 |
| cagr | -0.9451 |
| net_avg_win | 20.6311 |
| net_avg_loss | -36.9839 |
| avg_hold_time_bars | 3.3021 |
| exposure | 0.2123 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
