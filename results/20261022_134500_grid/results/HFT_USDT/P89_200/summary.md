# EMA Hourly Continuation — HFT/USDT P89_200

**Symbol:** HFT/USDT  |  **P_fast:** 89  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 241 |
| net_profit_factor | 0.7247 |
| net_win_rate | 0.5062 |
| gross_profit_factor | 1.0771 |
| gross_win_rate | 0.5187 |
| sharpe_ratio | -2.0754 |
| sortino_ratio | -0.6162 |
| max_drawdown | 0.3830 |
| cagr | -0.2519 |
| net_avg_win | 71.2596 |
| net_avg_loss | -100.8072 |
| avg_hold_time_bars | 10.5809 |
| exposure | 0.2108 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
