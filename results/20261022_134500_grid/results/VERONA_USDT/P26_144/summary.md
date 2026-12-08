# EMA Hourly Continuation — VERONA/USDT P26_144

**Symbol:** VERONA/USDT  |  **P_fast:** 26  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 254 |
| net_profit_factor | 0.4120 |
| net_win_rate | 0.3661 |
| gross_profit_factor | 0.5971 |
| gross_win_rate | 0.3701 |
| sharpe_ratio | -5.7708 |
| sortino_ratio | -1.7433 |
| max_drawdown | 0.6856 |
| cagr | -0.5688 |
| net_avg_win | 51.5481 |
| net_avg_loss | -72.2649 |
| avg_hold_time_bars | 19.9134 |
| exposure | 0.4215 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
