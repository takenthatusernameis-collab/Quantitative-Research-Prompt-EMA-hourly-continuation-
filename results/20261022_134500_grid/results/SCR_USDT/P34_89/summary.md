# EMA Hourly Continuation — SCR/USDT P34_89

**Symbol:** SCR/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 397 |
| net_profit_factor | 0.5835 |
| net_win_rate | 0.4761 |
| gross_profit_factor | 0.9460 |
| gross_win_rate | 0.4861 |
| sharpe_ratio | -4.6571 |
| sortino_ratio | -1.7559 |
| max_drawdown | 0.7118 |
| cagr | -0.5769 |
| net_avg_win | 51.3116 |
| net_avg_loss | -79.9030 |
| avg_hold_time_bars | 7.5214 |
| exposure | 0.2488 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
