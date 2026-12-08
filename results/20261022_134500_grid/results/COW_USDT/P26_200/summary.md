# EMA Hourly Continuation — COW/USDT P26_200

**Symbol:** COW/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 193 |
| net_profit_factor | 0.8003 |
| net_win_rate | 0.5181 |
| gross_profit_factor | 1.0856 |
| gross_win_rate | 0.5181 |
| sharpe_ratio | -1.2818 |
| sortino_ratio | -0.3364 |
| max_drawdown | 0.2550 |
| cagr | -0.1505 |
| net_avg_win | 80.8178 |
| net_avg_loss | -108.5819 |
| avg_hold_time_bars | 35.9223 |
| exposure | 0.5731 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
