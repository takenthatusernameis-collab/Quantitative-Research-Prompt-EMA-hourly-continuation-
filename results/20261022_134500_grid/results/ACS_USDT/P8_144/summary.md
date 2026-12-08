# EMA Hourly Continuation — ACS/USDT P8_144

**Symbol:** ACS/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 458 |
| net_profit_factor | 0.3942 |
| net_win_rate | 0.3603 |
| gross_profit_factor | 0.5731 |
| gross_win_rate | 0.3712 |
| sharpe_ratio | -8.4709 |
| sortino_ratio | -3.4201 |
| max_drawdown | 0.8999 |
| cagr | -0.8111 |
| net_avg_win | 35.4845 |
| net_avg_loss | -50.6959 |
| avg_hold_time_bars | 17.4279 |
| exposure | 0.6597 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
