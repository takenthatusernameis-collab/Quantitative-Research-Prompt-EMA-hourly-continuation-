# EMA Hourly Continuation — XAVA/USDT P12_34

**Symbol:** XAVA/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 553 |
| net_profit_factor | 0.1698 |
| net_win_rate | 0.3020 |
| gross_profit_factor | 0.5779 |
| gross_win_rate | 0.3599 |
| sharpe_ratio | -14.7600 |
| sortino_ratio | -6.9118 |
| max_drawdown | 0.9943 |
| cagr | -0.9768 |
| net_avg_win | 12.1774 |
| net_avg_loss | -31.0257 |
| avg_hold_time_bars | 6.8662 |
| exposure | 0.3164 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
