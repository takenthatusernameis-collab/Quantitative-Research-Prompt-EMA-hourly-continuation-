# EMA Hourly Continuation — ORAI/USDT P50_200

**Symbol:** ORAI/USDT  |  **P_fast:** 50  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 210 |
| net_profit_factor | 0.7781 |
| net_win_rate | 0.4905 |
| gross_profit_factor | 0.9693 |
| gross_win_rate | 0.4905 |
| sharpe_ratio | -1.5707 |
| sortino_ratio | -0.4353 |
| max_drawdown | 0.2778 |
| cagr | -0.1868 |
| net_avg_win | 83.9710 |
| net_avg_loss | -103.8853 |
| avg_hold_time_bars | 21.8381 |
| exposure | 0.3822 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
