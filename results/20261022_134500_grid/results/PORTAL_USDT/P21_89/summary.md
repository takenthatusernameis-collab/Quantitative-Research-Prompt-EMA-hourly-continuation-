# EMA Hourly Continuation — PORTAL/USDT P21_89

**Symbol:** PORTAL/USDT  |  **P_fast:** 21  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 496 |
| net_profit_factor | 0.6011 |
| net_win_rate | 0.4738 |
| gross_profit_factor | 0.8977 |
| gross_win_rate | 0.4778 |
| sharpe_ratio | -4.6071 |
| sortino_ratio | -1.9692 |
| max_drawdown | 0.7333 |
| cagr | -0.6039 |
| net_avg_win | 46.0941 |
| net_avg_loss | -69.0392 |
| avg_hold_time_bars | 8.6855 |
| exposure | 0.3590 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
