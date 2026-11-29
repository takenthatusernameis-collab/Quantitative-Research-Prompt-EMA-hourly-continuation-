# EMA Hourly Continuation — HEART/USDT P21_55

**Symbol:** HEART/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 735 |
| net_profit_factor | 0.4604 |
| net_win_rate | 0.4177 |
| gross_profit_factor | 0.7332 |
| gross_win_rate | 0.4259 |
| sharpe_ratio | -6.8209 |
| sortino_ratio | -2.5948 |
| max_drawdown | 0.9629 |
| cagr | -0.7256 |
| net_avg_win | 26.7169 |
| net_avg_loss | -41.6203 |
| avg_hold_time_bars | 6.9224 |
| exposure | 0.2313 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
