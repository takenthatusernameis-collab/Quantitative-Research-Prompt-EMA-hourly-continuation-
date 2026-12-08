# EMA Hourly Continuation — SPX/USDT P8_34

**Symbol:** SPX/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 793 |
| net_profit_factor | 0.5813 |
| net_win_rate | 0.4540 |
| gross_profit_factor | 0.9143 |
| gross_win_rate | 0.4641 |
| sharpe_ratio | -7.5103 |
| sortino_ratio | -4.0166 |
| max_drawdown | 0.9328 |
| cagr | -0.8558 |
| net_avg_win | 35.9020 |
| net_avg_loss | -51.3517 |
| avg_hold_time_bars | 5.0240 |
| exposure | 0.3293 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
