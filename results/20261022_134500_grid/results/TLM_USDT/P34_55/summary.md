# EMA Hourly Continuation — TLM/USDT P34_55

**Symbol:** TLM/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 484 |
| net_profit_factor | 0.3309 |
| net_win_rate | 0.3781 |
| gross_profit_factor | 0.7335 |
| gross_win_rate | 0.4277 |
| sharpe_ratio | -9.6829 |
| sortino_ratio | -4.1009 |
| max_drawdown | 0.9396 |
| cagr | -0.8669 |
| net_avg_win | 25.3586 |
| net_avg_loss | -46.5884 |
| avg_hold_time_bars | 3.3988 |
| exposure | 0.1360 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
