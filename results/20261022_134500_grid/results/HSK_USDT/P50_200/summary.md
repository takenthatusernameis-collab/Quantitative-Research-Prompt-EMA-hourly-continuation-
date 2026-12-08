# EMA Hourly Continuation — HSK/USDT P50_200

**Symbol:** HSK/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 219 |
| net_profit_factor | 0.4543 |
| net_win_rate | 0.4247 |
| gross_profit_factor | 0.7975 |
| gross_win_rate | 0.4521 |
| sharpe_ratio | -4.7755 |
| sortino_ratio | -1.3319 |
| max_drawdown | 0.6088 |
| cagr | -0.4864 |
| net_avg_win | 53.8403 |
| net_avg_loss | -87.4793 |
| avg_hold_time_bars | 18.2192 |
| exposure | 0.3298 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
