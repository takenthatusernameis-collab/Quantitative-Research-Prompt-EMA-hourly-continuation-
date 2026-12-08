# EMA Hourly Continuation — CCD/USDT P34_144

**Symbol:** CCD/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 446 |
| net_profit_factor | 0.4567 |
| net_win_rate | 0.4193 |
| gross_profit_factor | 0.8002 |
| gross_win_rate | 0.4327 |
| sharpe_ratio | -4.6999 |
| sortino_ratio | -1.3720 |
| max_drawdown | 0.8313 |
| cagr | -0.4963 |
| net_avg_win | 36.9895 |
| net_avg_loss | -58.4724 |
| avg_hold_time_bars | 19.3991 |
| exposure | 0.3915 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
