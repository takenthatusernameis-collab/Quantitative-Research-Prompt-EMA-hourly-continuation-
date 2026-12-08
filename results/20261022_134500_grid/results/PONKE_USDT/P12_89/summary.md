# EMA Hourly Continuation — PONKE/USDT P12_89

**Symbol:** PONKE/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 468 |
| net_profit_factor | 0.5510 |
| net_win_rate | 0.4274 |
| gross_profit_factor | 0.8202 |
| gross_win_rate | 0.4338 |
| sharpe_ratio | -5.9821 |
| sortino_ratio | -2.4556 |
| max_drawdown | 0.8085 |
| cagr | -0.6891 |
| net_avg_win | 49.1407 |
| net_avg_loss | -66.5512 |
| avg_hold_time_bars | 14.9786 |
| exposure | 0.5794 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
