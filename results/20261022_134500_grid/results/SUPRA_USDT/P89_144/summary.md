# EMA Hourly Continuation — SUPRA/USDT P89_144

**Symbol:** SUPRA/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 355 |
| net_profit_factor | 0.4820 |
| net_win_rate | 0.4028 |
| gross_profit_factor | 0.7287 |
| gross_win_rate | 0.4028 |
| sharpe_ratio | -6.2715 |
| sortino_ratio | -2.2489 |
| max_drawdown | 0.7821 |
| cagr | -0.6619 |
| net_avg_win | 50.3394 |
| net_avg_loss | -70.4444 |
| avg_hold_time_bars | 4.0169 |
| exposure | 0.1188 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
