# EMA Hourly Continuation — F/USDT P34_89

**Symbol:** F/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 381 |
| net_profit_factor | 0.4672 |
| net_win_rate | 0.4173 |
| gross_profit_factor | 0.7814 |
| gross_win_rate | 0.4278 |
| sharpe_ratio | -6.8131 |
| sortino_ratio | -2.5469 |
| max_drawdown | 0.8157 |
| cagr | -0.7074 |
| net_avg_win | 44.9076 |
| net_avg_loss | -68.8410 |
| avg_hold_time_bars | 10.1969 |
| exposure | 0.3237 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
