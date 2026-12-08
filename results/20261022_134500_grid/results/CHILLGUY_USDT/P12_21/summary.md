# EMA Hourly Continuation — CHILLGUY/USDT P12_21

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 803 |
| net_profit_factor | 0.3796 |
| net_win_rate | 0.4122 |
| gross_profit_factor | 0.7145 |
| gross_win_rate | 0.4384 |
| sharpe_ratio | -11.1673 |
| sortino_ratio | -6.0776 |
| max_drawdown | 0.9836 |
| cagr | -0.9493 |
| net_avg_win | 18.1738 |
| net_avg_loss | -33.5745 |
| avg_hold_time_bars | 2.7609 |
| exposure | 0.1847 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
