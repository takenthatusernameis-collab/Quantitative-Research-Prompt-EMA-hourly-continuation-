# EMA Hourly Continuation — KLV/USDT P34_89

**Symbol:** KLV/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 295 |
| net_profit_factor | 0.4241 |
| net_win_rate | 0.4441 |
| gross_profit_factor | 0.8188 |
| gross_win_rate | 0.4542 |
| sharpe_ratio | -5.6634 |
| sortino_ratio | -1.8517 |
| max_drawdown | 0.7389 |
| cagr | -0.6022 |
| net_avg_win | 40.3090 |
| net_avg_loss | -75.9208 |
| avg_hold_time_bars | 14.3085 |
| exposure | 0.3518 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
