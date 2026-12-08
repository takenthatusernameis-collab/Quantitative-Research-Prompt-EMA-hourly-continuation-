# EMA Hourly Continuation — TLM/USDT P12_21

**Symbol:** TLM/USDT  |  **P_fast:** 12  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 749 |
| net_profit_factor | 0.2911 |
| net_win_rate | 0.3538 |
| gross_profit_factor | 0.6429 |
| gross_win_rate | 0.3939 |
| sharpe_ratio | -13.6646 |
| sortino_ratio | -7.2314 |
| max_drawdown | 0.9938 |
| cagr | -0.9735 |
| net_avg_win | 15.3895 |
| net_avg_loss | -28.9496 |
| avg_hold_time_bars | 2.9800 |
| exposure | 0.1845 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
