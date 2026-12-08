# EMA Hourly Continuation — XAVA/USDT P20_200

**Symbol:** XAVA/USDT  |  **P_fast:** 20  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 165 |
| net_profit_factor | 0.6017 |
| net_win_rate | 0.4788 |
| gross_profit_factor | 0.9082 |
| gross_win_rate | 0.4848 |
| sharpe_ratio | -2.4969 |
| sortino_ratio | -0.6093 |
| max_drawdown | 0.4031 |
| cagr | -0.2538 |
| net_avg_win | 63.1795 |
| net_avg_loss | -96.4527 |
| avg_hold_time_bars | 48.9273 |
| exposure | 0.6727 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
