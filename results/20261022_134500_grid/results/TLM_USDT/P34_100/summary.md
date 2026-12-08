# EMA Hourly Continuation — TLM/USDT P34_100

**Symbol:** TLM/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 386 |
| net_profit_factor | 0.4594 |
| net_win_rate | 0.4041 |
| gross_profit_factor | 0.7647 |
| gross_win_rate | 0.4249 |
| sharpe_ratio | -6.6869 |
| sortino_ratio | -2.5146 |
| max_drawdown | 0.8094 |
| cagr | -0.6964 |
| net_avg_win | 43.9691 |
| net_avg_loss | -64.9181 |
| avg_hold_time_bars | 7.9326 |
| exposure | 0.2531 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
