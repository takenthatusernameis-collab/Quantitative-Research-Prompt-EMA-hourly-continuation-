# EMA Hourly Continuation — POLS/USDT P12_200

**Symbol:** POLS/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 359 |
| net_profit_factor | 0.4592 |
| net_win_rate | 0.3900 |
| gross_profit_factor | 0.6402 |
| gross_win_rate | 0.3955 |
| sharpe_ratio | -6.1358 |
| sortino_ratio | -2.2185 |
| max_drawdown | 0.7867 |
| cagr | -0.6512 |
| net_avg_win | 46.3197 |
| net_avg_loss | -64.4835 |
| avg_hold_time_bars | 23.3538 |
| exposure | 0.6987 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
