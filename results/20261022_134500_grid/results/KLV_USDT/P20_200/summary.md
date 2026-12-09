# EMA Hourly Continuation — KLV/USDT P20_200

**Symbol:** KLV/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 146 |
| net_profit_factor | 0.5221 |
| net_win_rate | 0.4521 |
| gross_profit_factor | 0.8243 |
| gross_win_rate | 0.4589 |
| sharpe_ratio | -3.2177 |
| sortino_ratio | -0.7288 |
| max_drawdown | 0.4333 |
| cagr | -0.3105 |
| net_avg_win | 66.0625 |
| net_avg_loss | -104.3806 |
| avg_hold_time_bars | 58.7123 |
| exposure | 0.7143 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
