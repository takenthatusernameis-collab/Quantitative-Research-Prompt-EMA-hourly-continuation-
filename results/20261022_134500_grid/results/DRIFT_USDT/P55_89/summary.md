# EMA Hourly Continuation — DRIFT/USDT P55_89

**Symbol:** DRIFT/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 340 |
| net_profit_factor | 0.4558 |
| net_win_rate | 0.3912 |
| gross_profit_factor | 0.7433 |
| gross_win_rate | 0.4118 |
| sharpe_ratio | -6.5649 |
| sortino_ratio | -2.3258 |
| max_drawdown | 0.7791 |
| cagr | -0.6680 |
| net_avg_win | 49.0669 |
| net_avg_loss | -69.1653 |
| avg_hold_time_bars | 4.9412 |
| exposure | 0.1400 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
