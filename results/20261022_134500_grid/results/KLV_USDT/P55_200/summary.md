# EMA Hourly Continuation — KLV/USDT P55_200

**Symbol:** KLV/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 168 |
| net_profit_factor | 0.4931 |
| net_win_rate | 0.4286 |
| gross_profit_factor | 0.7918 |
| gross_win_rate | 0.4345 |
| sharpe_ratio | -3.8747 |
| sortino_ratio | -0.9443 |
| max_drawdown | 0.4897 |
| cagr | -0.3778 |
| net_avg_win | 64.5710 |
| net_avg_loss | -98.2146 |
| avg_hold_time_bars | 31.3869 |
| exposure | 0.4394 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
