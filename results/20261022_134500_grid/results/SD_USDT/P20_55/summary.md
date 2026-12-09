# EMA Hourly Continuation — SD/USDT P20_55

**Symbol:** SD/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 499 |
| net_profit_factor | 0.4087 |
| net_win_rate | 0.3888 |
| gross_profit_factor | 0.6993 |
| gross_win_rate | 0.4028 |
| sharpe_ratio | -8.5437 |
| sortino_ratio | -3.6531 |
| max_drawdown | 0.9188 |
| cagr | -0.8304 |
| net_avg_win | 32.5489 |
| net_avg_loss | -50.6615 |
| avg_hold_time_bars | 6.2745 |
| exposure | 0.2588 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
