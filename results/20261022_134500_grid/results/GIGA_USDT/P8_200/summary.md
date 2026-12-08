# EMA Hourly Continuation — GIGA/USDT P8_200

**Symbol:** GIGA/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 206 |
| net_profit_factor | 0.5457 |
| net_win_rate | 0.4078 |
| gross_profit_factor | 0.6855 |
| gross_win_rate | 0.4078 |
| sharpe_ratio | -3.5775 |
| sortino_ratio | -0.9740 |
| max_drawdown | 0.4783 |
| cagr | -0.3657 |
| net_avg_win | 66.7422 |
| net_avg_loss | -84.2117 |
| avg_hold_time_bars | 46.8350 |
| exposure | 0.7974 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
