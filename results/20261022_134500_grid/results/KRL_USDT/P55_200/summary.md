# EMA Hourly Continuation — KRL/USDT P55_200

**Symbol:** KRL/USDT  |  **P_fast:** 55  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 121 |
| net_profit_factor | 0.3529 |
| net_win_rate | 0.4628 |
| gross_profit_factor | 1.0085 |
| gross_win_rate | 0.5041 |
| sharpe_ratio | -4.3715 |
| sortino_ratio | -0.8981 |
| max_drawdown | 0.5153 |
| cagr | -0.3925 |
| net_avg_win | 48.1746 |
| net_avg_loss | -117.6192 |
| avg_hold_time_bars | 38.2562 |
| exposure | 0.3857 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
