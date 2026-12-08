# EMA Hourly Continuation — PONKE/USDT P12_50

**Symbol:** PONKE/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 731 |
| net_profit_factor | 0.4659 |
| net_win_rate | 0.3858 |
| gross_profit_factor | 0.7448 |
| gross_win_rate | 0.3926 |
| sharpe_ratio | -10.1694 |
| sortino_ratio | -5.1996 |
| max_drawdown | 0.9716 |
| cagr | -0.9202 |
| net_avg_win | 29.9958 |
| net_avg_loss | -40.4321 |
| avg_hold_time_bars | 5.7825 |
| exposure | 0.3494 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
