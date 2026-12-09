# EMA Hourly Continuation — ZEUS/USDT P21_89

**Symbol:** ZEUS/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 614 |
| net_profit_factor | 0.5393 |
| net_win_rate | 0.3811 |
| gross_profit_factor | 0.7661 |
| gross_win_rate | 0.3844 |
| sharpe_ratio | -8.5774 |
| sortino_ratio | -4.0349 |
| max_drawdown | 0.9326 |
| cagr | -0.8550 |
| net_avg_win | 46.4728 |
| net_avg_loss | -53.0652 |
| avg_hold_time_bars | 6.9332 |
| exposure | 0.3548 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
