# EMA Hourly Continuation — GIGA/USDT P12_21

**Symbol:** GIGA/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 834 |
| net_profit_factor | 0.4210 |
| net_win_rate | 0.4041 |
| gross_profit_factor | 0.8607 |
| gross_win_rate | 0.4281 |
| sharpe_ratio | -11.6575 |
| sortino_ratio | -6.4513 |
| max_drawdown | 0.9877 |
| cagr | -0.9581 |
| net_avg_win | 21.3038 |
| net_avg_loss | -34.3141 |
| avg_hold_time_bars | 2.7686 |
| exposure | 0.1908 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
