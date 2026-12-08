# EMA Hourly Continuation — PNUT/USDT P26_55

**Symbol:** PNUT/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 524 |
| net_profit_factor | 0.5010 |
| net_win_rate | 0.4466 |
| gross_profit_factor | 0.9269 |
| gross_win_rate | 0.4618 |
| sharpe_ratio | -7.3069 |
| sortino_ratio | -3.2005 |
| max_drawdown | 0.8816 |
| cagr | -0.7866 |
| net_avg_win | 37.8202 |
| net_avg_loss | -60.9142 |
| avg_hold_time_bars | 4.7939 |
| exposure | 0.2076 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
