# EMA Hourly Continuation — MAVIA/USDT P20_34

**Symbol:** MAVIA/USDT  |  **P_fast:** 20  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 711 |
| net_profit_factor | 0.4011 |
| net_win_rate | 0.4262 |
| gross_profit_factor | 0.8187 |
| gross_win_rate | 0.4388 |
| sharpe_ratio | -10.8800 |
| sortino_ratio | -5.5845 |
| max_drawdown | 0.9792 |
| cagr | -0.9376 |
| net_avg_win | 21.6068 |
| net_avg_loss | -40.0075 |
| avg_hold_time_bars | 3.2293 |
| exposure | 0.1913 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
