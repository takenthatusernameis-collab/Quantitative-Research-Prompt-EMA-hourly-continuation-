# EMA Hourly Continuation — PORTAL/USDT P8_21

**Symbol:** PORTAL/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 937 |
| net_profit_factor | 0.3588 |
| net_win_rate | 0.3981 |
| gross_profit_factor | 0.6968 |
| gross_win_rate | 0.4194 |
| sharpe_ratio | -12.6546 |
| sortino_ratio | -7.3935 |
| max_drawdown | 0.9937 |
| cagr | -0.9749 |
| net_avg_win | 14.9067 |
| net_avg_loss | -27.4753 |
| avg_hold_time_bars | 3.0800 |
| exposure | 0.2405 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
