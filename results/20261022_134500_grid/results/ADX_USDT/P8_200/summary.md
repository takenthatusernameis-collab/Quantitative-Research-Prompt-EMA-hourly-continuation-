# EMA Hourly Continuation — ADX/USDT P8_200

**Symbol:** ADX/USDT  |  **P_fast:** 8  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 220 |
| net_profit_factor | 0.5909 |
| net_win_rate | 0.4636 |
| gross_profit_factor | 0.8850 |
| gross_win_rate | 0.4727 |
| sharpe_ratio | -3.2019 |
| sortino_ratio | -0.9051 |
| max_drawdown | 0.4557 |
| cagr | -0.3522 |
| net_avg_win | 63.4789 |
| net_avg_loss | -92.8610 |
| avg_hold_time_bars | 40.7500 |
| exposure | 0.7471 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
