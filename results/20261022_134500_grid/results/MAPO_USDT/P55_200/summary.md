# EMA Hourly Continuation — MAPO/USDT P55_200

**Symbol:** MAPO/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 176 |
| net_profit_factor | 0.3651 |
| net_win_rate | 0.3693 |
| gross_profit_factor | 0.6059 |
| gross_win_rate | 0.3750 |
| sharpe_ratio | -5.3103 |
| sortino_ratio | -1.3443 |
| max_drawdown | 0.6170 |
| cagr | -0.4796 |
| net_avg_win | 52.3017 |
| net_avg_loss | -83.8932 |
| avg_hold_time_bars | 24.6477 |
| exposure | 0.3615 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
