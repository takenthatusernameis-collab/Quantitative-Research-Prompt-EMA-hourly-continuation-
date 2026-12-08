# EMA Hourly Continuation — DMTR/USDT P8_12

**Symbol:** DMTR/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 835 |
| net_profit_factor | 0.1760 |
| net_win_rate | 0.3210 |
| gross_profit_factor | 0.5222 |
| gross_win_rate | 0.3725 |
| sharpe_ratio | -17.8281 |
| sortino_ratio | -10.2154 |
| max_drawdown | 0.9994 |
| cagr | -0.9955 |
| net_avg_win | 7.9638 |
| net_avg_loss | -21.3903 |
| avg_hold_time_bars | 2.4862 |
| exposure | 0.1730 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
