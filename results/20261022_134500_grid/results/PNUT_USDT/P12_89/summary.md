# EMA Hourly Continuation — PNUT/USDT P12_89

**Symbol:** PNUT/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 406 |
| net_profit_factor | 0.5103 |
| net_win_rate | 0.4409 |
| gross_profit_factor | 0.8183 |
| gross_win_rate | 0.4532 |
| sharpe_ratio | -5.6467 |
| sortino_ratio | -2.1573 |
| max_drawdown | 0.7639 |
| cagr | -0.6463 |
| net_avg_win | 44.3521 |
| net_avg_loss | -68.5384 |
| avg_hold_time_bars | 16.0197 |
| exposure | 0.5376 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
