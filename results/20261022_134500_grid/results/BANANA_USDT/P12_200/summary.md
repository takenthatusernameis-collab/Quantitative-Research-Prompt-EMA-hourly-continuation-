# EMA Hourly Continuation — BANANA/USDT P12_200

**Symbol:** BANANA/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 181 |
| net_profit_factor | 0.7398 |
| net_win_rate | 0.5138 |
| gross_profit_factor | 1.0630 |
| gross_win_rate | 0.5193 |
| sharpe_ratio | -1.6041 |
| sortino_ratio | -0.4022 |
| max_drawdown | 0.2937 |
| cagr | -0.1823 |
| net_avg_win | 74.1766 |
| net_avg_loss | -105.9679 |
| avg_hold_time_bars | 50.9613 |
| exposure | 0.7625 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
