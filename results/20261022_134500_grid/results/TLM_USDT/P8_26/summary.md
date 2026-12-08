# EMA Hourly Continuation — TLM/USDT P8_26

**Symbol:** TLM/USDT  |  **P_fast:** 8  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 788 |
| net_profit_factor | 0.3939 |
| net_win_rate | 0.3985 |
| gross_profit_factor | 0.7171 |
| gross_win_rate | 0.4162 |
| sharpe_ratio | -11.0535 |
| sortino_ratio | -5.9045 |
| max_drawdown | 0.9836 |
| cagr | -0.9460 |
| net_avg_win | 20.3321 |
| net_avg_loss | -34.1912 |
| avg_hold_time_bars | 4.7995 |
| exposure | 0.3126 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
