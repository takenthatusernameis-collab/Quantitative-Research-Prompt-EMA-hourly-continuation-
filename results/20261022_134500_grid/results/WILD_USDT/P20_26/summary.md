# EMA Hourly Continuation — WILD/USDT P20_26

**Symbol:** WILD/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 611 |
| net_profit_factor | 0.3732 |
| net_win_rate | 0.3715 |
| gross_profit_factor | 0.8802 |
| gross_win_rate | 0.3961 |
| sharpe_ratio | -11.9469 |
| sortino_ratio | -5.6655 |
| max_drawdown | 0.9820 |
| cagr | -0.9461 |
| net_avg_win | 25.7508 |
| net_avg_loss | -40.7870 |
| avg_hold_time_bars | 2.8183 |
| exposure | 0.1435 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
