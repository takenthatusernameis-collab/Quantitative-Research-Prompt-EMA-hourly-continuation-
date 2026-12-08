# EMA Hourly Continuation — POND/USDT P50_89

**Symbol:** POND/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 412 |
| net_profit_factor | 0.4267 |
| net_win_rate | 0.3714 |
| gross_profit_factor | 0.7840 |
| gross_win_rate | 0.3859 |
| sharpe_ratio | -8.0651 |
| sortino_ratio | -3.1212 |
| max_drawdown | 0.8783 |
| cagr | -0.7797 |
| net_avg_win | 42.5257 |
| net_avg_loss | -58.8699 |
| avg_hold_time_bars | 5.5461 |
| exposure | 0.1904 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
