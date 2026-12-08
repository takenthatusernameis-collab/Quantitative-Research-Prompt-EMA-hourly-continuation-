# EMA Hourly Continuation — DYM/USDT P26_200

**Symbol:** DYM/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 210 |
| net_profit_factor | 0.7955 |
| net_win_rate | 0.5048 |
| gross_profit_factor | 1.0247 |
| gross_win_rate | 0.5095 |
| sharpe_ratio | -1.3646 |
| sortino_ratio | -0.3797 |
| max_drawdown | 0.2618 |
| cagr | -0.1653 |
| net_avg_win | 80.4397 |
| net_avg_loss | -103.0619 |
| avg_hold_time_bars | 32.4143 |
| exposure | 0.5673 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
