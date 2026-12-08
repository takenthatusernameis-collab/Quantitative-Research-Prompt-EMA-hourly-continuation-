# EMA Hourly Continuation — DYM/USDT P12_200

**Symbol:** DYM/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 223 |
| net_profit_factor | 0.7136 |
| net_win_rate | 0.4933 |
| gross_profit_factor | 0.9642 |
| gross_win_rate | 0.4978 |
| sharpe_ratio | -1.9860 |
| sortino_ratio | -0.5655 |
| max_drawdown | 0.3569 |
| cagr | -0.2362 |
| net_avg_win | 69.8920 |
| net_avg_loss | -95.3479 |
| avg_hold_time_bars | 39.0673 |
| exposure | 0.7260 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
