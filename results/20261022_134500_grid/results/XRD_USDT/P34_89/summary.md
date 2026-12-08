# EMA Hourly Continuation — XRD/USDT P34_89

**Symbol:** XRD/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 340 |
| net_profit_factor | 0.3466 |
| net_win_rate | 0.3676 |
| gross_profit_factor | 0.5798 |
| gross_win_rate | 0.3765 |
| sharpe_ratio | -7.2551 |
| sortino_ratio | -2.5270 |
| max_drawdown | 0.8278 |
| cagr | -0.7202 |
| net_avg_win | 35.0222 |
| net_avg_loss | -58.7464 |
| avg_hold_time_bars | 9.5618 |
| exposure | 0.2709 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
