# EMA Hourly Continuation — TOSHI/USDT P8_144

**Symbol:** TOSHI/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 316 |
| net_profit_factor | 0.6022 |
| net_win_rate | 0.4494 |
| gross_profit_factor | 0.8891 |
| gross_win_rate | 0.4684 |
| sharpe_ratio | -3.8806 |
| sortino_ratio | -1.3075 |
| max_drawdown | 0.6100 |
| cagr | -0.4648 |
| net_avg_win | 61.6467 |
| net_avg_loss | -83.5425 |
| avg_hold_time_bars | 27.1076 |
| exposure | 0.7080 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
