# EMA Hourly Continuation — CHILLGUY/USDT P21_200

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 181 |
| net_profit_factor | 0.7376 |
| net_win_rate | 0.4807 |
| gross_profit_factor | 0.9423 |
| gross_win_rate | 0.4862 |
| sharpe_ratio | -1.7496 |
| sortino_ratio | -0.4482 |
| max_drawdown | 0.3072 |
| cagr | -0.1925 |
| net_avg_win | 82.0538 |
| net_avg_loss | -102.9569 |
| avg_hold_time_bars | 41.6243 |
| exposure | 0.6278 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
