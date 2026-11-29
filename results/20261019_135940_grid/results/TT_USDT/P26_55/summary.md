# EMA Hourly Continuation — TT/USDT P26_55

**Symbol:** TT/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 1177 |
| net_profit_factor | 0.2930 |
| net_win_rate | 0.2770 |
| gross_profit_factor | 0.6366 |
| gross_win_rate | 0.2906 |
| sharpe_ratio | -14.9981 |
| sortino_ratio | -7.3321 |
| max_drawdown | 0.9999 |
| cagr | -0.9745 |
| net_avg_win | 12.7122 |
| net_avg_loss | -16.6195 |
| avg_hold_time_bars | 4.8972 |
| exposure | 0.2608 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
