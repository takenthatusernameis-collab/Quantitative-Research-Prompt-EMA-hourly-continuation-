# EMA Hourly Continuation — VERONA/USDT P55_144

**Symbol:** VERONA/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 225 |
| net_profit_factor | 0.4825 |
| net_win_rate | 0.4044 |
| gross_profit_factor | 0.7097 |
| gross_win_rate | 0.4133 |
| sharpe_ratio | -4.4398 |
| sortino_ratio | -1.2690 |
| max_drawdown | 0.5670 |
| cagr | -0.4497 |
| net_avg_win | 57.2334 |
| net_avg_loss | -80.5618 |
| avg_hold_time_bars | 13.5156 |
| exposure | 0.2534 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
