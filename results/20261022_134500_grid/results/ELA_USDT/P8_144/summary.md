# EMA Hourly Continuation — ELA/USDT P8_144

**Symbol:** ELA/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 386 |
| net_profit_factor | 0.4622 |
| net_win_rate | 0.3990 |
| gross_profit_factor | 0.6956 |
| gross_win_rate | 0.4119 |
| sharpe_ratio | -5.9189 |
| sortino_ratio | -2.2172 |
| max_drawdown | 0.7658 |
| cagr | -0.6478 |
| net_avg_win | 42.4370 |
| net_avg_loss | -60.9503 |
| avg_hold_time_bars | 21.4611 |
| exposure | 0.6903 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
