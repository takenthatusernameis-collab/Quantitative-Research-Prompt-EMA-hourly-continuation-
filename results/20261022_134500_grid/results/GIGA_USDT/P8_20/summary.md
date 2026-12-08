# EMA Hourly Continuation — GIGA/USDT P8_20

**Symbol:** GIGA/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 908 |
| net_profit_factor | 0.5040 |
| net_win_rate | 0.4075 |
| gross_profit_factor | 0.9033 |
| gross_win_rate | 0.4262 |
| sharpe_ratio | -11.2151 |
| sortino_ratio | -6.4571 |
| max_drawdown | 0.9875 |
| cagr | -0.9565 |
| net_avg_win | 27.0997 |
| net_avg_loss | -36.9798 |
| avg_hold_time_bars | 3.3183 |
| exposure | 0.2490 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
