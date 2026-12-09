# EMA Hourly Continuation — KLV/USDT P21_55

**Symbol:** KLV/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 484 |
| net_profit_factor | 0.2678 |
| net_win_rate | 0.3719 |
| gross_profit_factor | 0.5793 |
| gross_win_rate | 0.3843 |
| sharpe_ratio | -10.6392 |
| sortino_ratio | -4.5054 |
| max_drawdown | 0.9610 |
| cagr | -0.9051 |
| net_avg_win | 19.5093 |
| net_avg_loss | -43.1396 |
| avg_hold_time_bars | 6.8678 |
| exposure | 0.2770 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
