# EMA Hourly Continuation — TLM/USDT P50_89

**Symbol:** TLM/USDT  |  **P_fast:** 50  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 389 |
| net_profit_factor | 0.3868 |
| net_win_rate | 0.3959 |
| gross_profit_factor | 0.7718 |
| gross_win_rate | 0.4190 |
| sharpe_ratio | -7.9221 |
| sortino_ratio | -3.0246 |
| max_drawdown | 0.8619 |
| cagr | -0.7615 |
| net_avg_win | 35.3080 |
| net_avg_loss | -59.8117 |
| avg_hold_time_bars | 5.2005 |
| exposure | 0.1672 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
