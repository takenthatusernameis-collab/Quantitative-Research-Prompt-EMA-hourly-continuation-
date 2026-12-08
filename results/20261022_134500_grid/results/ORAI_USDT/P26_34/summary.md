# EMA Hourly Continuation — ORAI/USDT P26_34

**Symbol:** ORAI/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 606 |
| net_profit_factor | 0.3529 |
| net_win_rate | 0.3779 |
| gross_profit_factor | 0.7977 |
| gross_win_rate | 0.4010 |
| sharpe_ratio | -11.3071 |
| sortino_ratio | -5.3250 |
| max_drawdown | 0.9765 |
| cagr | -0.9353 |
| net_avg_win | 23.2515 |
| net_avg_loss | -40.0256 |
| avg_hold_time_bars | 2.5050 |
| exposure | 0.1265 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
