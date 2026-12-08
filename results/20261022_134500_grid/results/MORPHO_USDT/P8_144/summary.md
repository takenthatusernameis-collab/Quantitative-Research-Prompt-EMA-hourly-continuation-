# EMA Hourly Continuation — MORPHO/USDT P8_144

**Symbol:** MORPHO/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 262 |
| net_profit_factor | 0.6543 |
| net_win_rate | 0.4885 |
| gross_profit_factor | 0.9189 |
| gross_win_rate | 0.4924 |
| sharpe_ratio | -2.5152 |
| sortino_ratio | -0.7801 |
| max_drawdown | 0.4680 |
| cagr | -0.3077 |
| net_avg_win | 58.5242 |
| net_avg_loss | -85.4355 |
| avg_hold_time_bars | 33.6489 |
| exposure | 0.7347 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
