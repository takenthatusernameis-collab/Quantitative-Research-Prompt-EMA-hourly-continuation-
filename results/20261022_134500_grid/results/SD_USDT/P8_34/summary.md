# EMA Hourly Continuation — SD/USDT P8_34

**Symbol:** SD/USDT  |  **P_fast:** 8  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 700 |
| net_profit_factor | 0.3798 |
| net_win_rate | 0.3929 |
| gross_profit_factor | 0.6894 |
| gross_win_rate | 0.4043 |
| sharpe_ratio | -10.6780 |
| sortino_ratio | -5.3420 |
| max_drawdown | 0.9770 |
| cagr | -0.9326 |
| net_avg_win | 21.7291 |
| net_avg_loss | -37.0211 |
| avg_hold_time_bars | 6.0729 |
| exposure | 0.3514 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
