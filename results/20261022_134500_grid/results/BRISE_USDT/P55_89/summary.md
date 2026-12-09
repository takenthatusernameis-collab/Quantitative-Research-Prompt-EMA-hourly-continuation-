# EMA Hourly Continuation — BRISE/USDT P55_89

**Symbol:** BRISE/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 421 |
| net_profit_factor | 0.2682 |
| net_win_rate | 0.2827 |
| gross_profit_factor | 0.4692 |
| gross_win_rate | 0.2827 |
| sharpe_ratio | -11.3821 |
| sortino_ratio | -4.5755 |
| max_drawdown | 0.9486 |
| cagr | -0.8852 |
| net_avg_win | 29.2042 |
| net_avg_loss | -42.9133 |
| avg_hold_time_bars | 3.4869 |
| exposure | 0.1223 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
