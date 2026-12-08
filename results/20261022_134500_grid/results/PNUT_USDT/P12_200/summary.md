# EMA Hourly Continuation — PNUT/USDT P12_200

**Symbol:** PNUT/USDT  |  **P_fast:** 12  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 110 |
| net_profit_factor | 0.6685 |
| net_win_rate | 0.4636 |
| gross_profit_factor | 0.8584 |
| gross_win_rate | 0.4636 |
| sharpe_ratio | -1.7050 |
| sortino_ratio | -0.3419 |
| max_drawdown | 0.2054 |
| cagr | -0.1460 |
| net_avg_win | 77.4403 |
| net_avg_loss | -100.1399 |
| avg_hold_time_bars | 93.2636 |
| exposure | 0.8479 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
