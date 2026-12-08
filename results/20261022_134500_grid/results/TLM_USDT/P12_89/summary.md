# EMA Hourly Continuation — TLM/USDT P12_89

**Symbol:** TLM/USDT  |  **P_fast:** 12  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 439 |
| net_profit_factor | 0.4934 |
| net_win_rate | 0.4237 |
| gross_profit_factor | 0.7629 |
| gross_win_rate | 0.4351 |
| sharpe_ratio | -6.1102 |
| sortino_ratio | -2.4233 |
| max_drawdown | 0.8065 |
| cagr | -0.6885 |
| net_avg_win | 41.9086 |
| net_avg_loss | -62.4429 |
| avg_hold_time_bars | 13.7016 |
| exposure | 0.4971 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
