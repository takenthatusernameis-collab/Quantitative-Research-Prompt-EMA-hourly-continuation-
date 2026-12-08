# EMA Hourly Continuation — TLOS/USDT P8_26

**Symbol:** TLOS/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 622 |
| net_profit_factor | 0.3003 |
| net_win_rate | 0.4035 |
| gross_profit_factor | 0.9175 |
| gross_win_rate | 0.4743 |
| sharpe_ratio | -11.8365 |
| sortino_ratio | -5.6707 |
| max_drawdown | 0.9852 |
| cagr | -0.9531 |
| net_avg_win | 16.8385 |
| net_avg_loss | -37.9390 |
| avg_hold_time_bars | 6.0981 |
| exposure | 0.3161 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
