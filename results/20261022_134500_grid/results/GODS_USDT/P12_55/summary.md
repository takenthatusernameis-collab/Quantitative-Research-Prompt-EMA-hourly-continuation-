# EMA Hourly Continuation — GODS/USDT P12_55

**Symbol:** GODS/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 479 |
| net_profit_factor | 0.4116 |
| net_win_rate | 0.4593 |
| gross_profit_factor | 0.8191 |
| gross_win_rate | 0.4864 |
| sharpe_ratio | -6.5105 |
| sortino_ratio | -2.6999 |
| max_drawdown | 0.8401 |
| cagr | -0.7360 |
| net_avg_win | 26.6699 |
| net_avg_loss | -55.0351 |
| avg_hold_time_bars | 8.5324 |
| exposure | 0.3406 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
