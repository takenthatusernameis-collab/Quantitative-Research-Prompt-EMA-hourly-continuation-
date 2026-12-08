# EMA Hourly Continuation — CHILLGUY/USDT P144_200

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 144  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 211 |
| net_profit_factor | 0.6323 |
| net_win_rate | 0.4929 |
| gross_profit_factor | 1.0146 |
| gross_win_rate | 0.5071 |
| sharpe_ratio | -2.8197 |
| sortino_ratio | -0.7792 |
| max_drawdown | 0.4545 |
| cagr | -0.3152 |
| net_avg_win | 66.9171 |
| net_avg_loss | -102.8563 |
| avg_hold_time_bars | 4.6493 |
| exposure | 0.0818 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
