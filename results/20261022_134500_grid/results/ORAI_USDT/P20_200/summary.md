# EMA Hourly Continuation — ORAI/USDT P20_200

**Symbol:** ORAI/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 245 |
| net_profit_factor | 0.7984 |
| net_win_rate | 0.4939 |
| gross_profit_factor | 0.9759 |
| gross_win_rate | 0.4939 |
| sharpe_ratio | -1.4720 |
| sortino_ratio | -0.4443 |
| max_drawdown | 0.2643 |
| cagr | -0.1881 |
| net_avg_win | 81.2485 |
| net_avg_loss | -99.3077 |
| avg_hold_time_bars | 29.4041 |
| exposure | 0.6003 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
