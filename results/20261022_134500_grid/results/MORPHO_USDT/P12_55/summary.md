# EMA Hourly Continuation — MORPHO/USDT P12_55

**Symbol:** MORPHO/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 555 |
| net_profit_factor | 0.4826 |
| net_win_rate | 0.4378 |
| gross_profit_factor | 0.8069 |
| gross_win_rate | 0.4577 |
| sharpe_ratio | -6.9037 |
| sortino_ratio | -3.1058 |
| max_drawdown | 0.8735 |
| cagr | -0.7734 |
| net_avg_win | 33.3677 |
| net_avg_loss | -53.8451 |
| avg_hold_time_bars | 8.1820 |
| exposure | 0.3784 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
