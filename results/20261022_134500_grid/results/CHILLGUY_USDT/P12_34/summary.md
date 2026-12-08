# EMA Hourly Continuation — CHILLGUY/USDT P12_34

**Symbol:** CHILLGUY/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 697 |
| net_profit_factor | 0.4881 |
| net_win_rate | 0.4405 |
| gross_profit_factor | 0.8011 |
| gross_win_rate | 0.4591 |
| sharpe_ratio | -7.6425 |
| sortino_ratio | -3.8456 |
| max_drawdown | 0.9271 |
| cagr | -0.8428 |
| net_avg_win | 28.5984 |
| net_avg_loss | -46.1196 |
| avg_hold_time_bars | 4.5466 |
| exposure | 0.2641 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
