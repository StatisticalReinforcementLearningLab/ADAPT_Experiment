# Prior Mean and Variance Summary

`prior_variance` is the diagonal entry of the prior covariance. For `q_td_modify_joint`, the full covariance remains in `rl_priors.json`; this table reports marginal variances.

## PF Priors

| prior_family | model | block | index | feature | prior_mean | prior_variance |
| --- | --- | --- | --- | --- | --- | --- |
| PF | fourSC | theta | 0 | intercept | -0.155474 | 0.154402 |
| PF | fourSC | theta | 1 | stepCountNext4HourLag1 | 0.018640 | 0.029948 |
| PF | fourSC | theta | 2 | yesterdayStepCount | 0.748945 | 0.065030 |
| PF | fourSC | theta | 3 | prior2HourStepCount | 0.177527 | 0.041508 |
| PF | fourSC | theta | 4 | activitySuggestionInteractLast7Days | 0.090100 | 0.061370 |
| PF | fourSC | theta | 5 | isWeekend | 0.016251 | 0.061932 |
| PF | fourSC | theta | 6 | decisionTimeSlot | -0.094425 | 0.141309 |
| PF | fourSC | theta | 7 | perceivedUtilityLastWeek | 0.022994 | 0.100920 |
| PF | fourSC | theta | 8 | caeAverageLastWeek | -0.020388 | 0.045871 |
| PF | fourSC | theta | 9 | Ah | -0.008758 | 0.055642 |
| PF | fourSC | theta | 10 | Ah*yesterdayStepCount | 0.131225 | 0.070027 |
| PF | fourSC | theta | 11 | Ah*prior2HourStepCount | -0.013316 | 0.044701 |
| PF | fourSC | theta | 12 | Ah*perceivedUtilityLastWeek | -0.055009 | 0.053690 |
| PF | fourSC | theta | 13 | Ah*caeAverageLastWeek | 0.035281 | 0.047946 |
| PF | fourSC | theta | 14 | Ah*decisionTimeSlot | 0.020014 | 0.026733 |
| PF | antic | theta | 0 | intercept | 0.364538 | 0.022981 |
| PF | antic | theta | 1 | anticipated_affect_yesterday | 0.101944 | 0.006685 |
| PF | antic | theta | 2 | perceived_utility_lastweek | 0.061845 | 0.008691 |
| PF | antic | theta | 3 | CAE_avg_lastweek | 0.293870 | 0.010753 |
| PF | antic | theta | 4 | A0_morning | 0.024835 | 0.002934 |
| PF | antic | theta | 5 | A1_afternoon | 0.057047 | 0.002323 |
| PF | antic | theta | 6 | A0_morning_by_perceived_utility_lastweek | -0.011584 | 0.003878 |
| PF | antic | theta | 7 | A1_afternoon_by_perceived_utility_lastweek | -0.033874 | 0.002887 |
| PF | antic | theta | 8 | A0_morning_by_CAE_avg_lastweek | -0.005805 | 0.005319 |
| PF | antic | theta | 9 | A1_afternoon_by_CAE_avg_lastweek | -0.006618 | 0.005247 |
| PF | CAE | theta | 0 | intercept | -0.096003 | 0.093875 |
| PF | CAE | theta | 1 | CAE_avg_lastweek | 0.872151 | 0.057099 |
| PF | CAE | theta | 2 | fourSC_ewma | -0.045210 | 0.017361 |
| PF | CAE | theta | 3 | anticipated_affect_ewma | 0.220531 | 0.017803 |
| PF | CAE_short | theta | 0 | intercept | -0.000115 | 0.066345 |
| PF | CAE_short | theta | 1 | caeAverage | 0.974078 | 0.062139 |

## RL Priors

| prior_family | model | block | index | feature | prior_mean | prior_variance |
| --- | --- | --- | --- | --- | --- | --- |
| RL | reward_shaping | eta | 0 | intercept | 0.004106 | 0.006539 |
| RL | reward_shaping | eta | 1 | weekday_vs_weekend | 0.000684 | 0.000182 |
| RL | reward_shaping | eta | 2 | slot_pm | 0.002053 | 0.001635 |
| RL | reward_shaping | eta | 3 | E_w | 0.050884 | 0.002109 |
| RL | reward_shaping | eta | 4 | b_hat | 0.062552 | 0.003775 |
| RL | reward_shaping | eta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | reward_shaping | eta | 6 | M_Y_anticipated_affect_ewma | 0.076013 | 0.005256 |
| RL | reward_shaping | eta | 7 | M_Y_fourSC_ewma | 0.003420 | 0.004973 |
| RL | reward_shaping | eta | 8 | M_E_pageview_ewma | 0.002316 | 0.001999 |
| RL | reward_shaping | eta | 9 | M_E_fitbit_wear_ewma | -0.017050 | 0.006200 |
| RL | reward_shaping | eta | 10 | M_E_survey_complete_ewma | 0.025127 | 0.004221 |
| RL | reward_shaping | eta | 11 | yesterday_step_count | -0.000277 | 0.010278 |
| RL | reward_shaping | eta | 12 | prior2hour_step_count | -0.029060 | 0.012425 |
| RL | reward_shaping | eta | 13 | walk_interaction_7d | -0.015682 | 0.011674 |
| RL | redistribution_stage1_AA | eta | 0 | intercept | 0.189568 | 0.012666 |
| RL | redistribution_stage1_AA | eta | 1 | E_w | 0.003938 | 0.001964 |
| RL | redistribution_stage1_AA | eta | 2 | b_hat | 0.094351 | 0.002867 |
| RL | redistribution_stage1_AA | eta | 3 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_AA | eta | 4 | M_Y_anticipated_affect_ewma | 0.227597 | 0.002720 |
| RL | redistribution_stage1_AA | eta | 5 | M_Y_fourSC_ewma | -0.010701 | 0.001878 |
| RL | redistribution_stage1_AA | eta | 6 | M_E_pageview_ewma | 0.019923 | 0.000356 |
| RL | redistribution_stage1_AA | eta | 7 | M_E_fitbit_wear_ewma | -0.007555 | 0.001045 |
| RL | redistribution_stage1_AA | eta | 8 | M_E_survey_complete_ewma | -0.032393 | 0.001221 |
| RL | redistribution_stage1_AA | eta | 9 | yesterday_step_count | 0.013712 | 0.000953 |
| RL | redistribution_stage1_AA | eta | 10 | prior2hour_step_count | 0.007413 | 0.000519 |
| RL | redistribution_stage1_AA | eta | 11 | walk_interaction_7d | 0.006147 | 0.001648 |
| RL | redistribution_stage1_AA | eta | 12 | A | 0.004432 | 0.001046 |
| RL | redistribution_stage1_AA | eta | 13 | A*E_w | -0.000647 | 0.000916 |
| RL | redistribution_stage1_AA | eta | 14 | A*b_hat | 1.401931e-05 | 0.001846 |
| RL | redistribution_stage1_AA | eta | 15 | A*b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_AA | eta | 16 | A*yesterday_step_count | -0.004890 | 0.002101 |
| RL | redistribution_stage1_AA | eta | 17 | A*prior2hour_step_count | 0.009842 | 0.000632 |
| RL | redistribution_stage1_AA | eta | 18 | A*walk_interaction_7d | -0.011591 | 0.001001 |
| RL | redistribution_stage1_AA | eta | 19 | A*slot_pm | 0.005234 | 0.001444 |
| RL | redistribution_stage1_FW | eta | 0 | intercept | 0.272985 | 0.039470 |
| RL | redistribution_stage1_FW | eta | 1 | E_w | 0.032228 | 0.011245 |
| RL | redistribution_stage1_FW | eta | 2 | b_hat | 0.010267 | 0.011388 |
| RL | redistribution_stage1_FW | eta | 3 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_FW | eta | 4 | M_Y_anticipated_affect_ewma | -0.051919 | 0.018487 |
| RL | redistribution_stage1_FW | eta | 5 | M_Y_fourSC_ewma | -0.049532 | 0.016088 |
| RL | redistribution_stage1_FW | eta | 6 | M_E_pageview_ewma | 0.041456 | 0.001220 |
| RL | redistribution_stage1_FW | eta | 7 | M_E_fitbit_wear_ewma | 0.235676 | 0.017090 |
| RL | redistribution_stage1_FW | eta | 8 | M_E_survey_complete_ewma | -0.029206 | 0.010826 |
| RL | redistribution_stage1_FW | eta | 9 | yesterday_step_count | 0.048710 | 0.006625 |
| RL | redistribution_stage1_FW | eta | 10 | prior2hour_step_count | -0.005229 | 0.007737 |
| RL | redistribution_stage1_FW | eta | 11 | walk_interaction_7d | 0.043392 | 0.023550 |
| RL | redistribution_stage1_FW | eta | 12 | A | 0.040473 | 0.015759 |
| RL | redistribution_stage1_FW | eta | 13 | A*E_w | -0.015563 | 0.007446 |
| RL | redistribution_stage1_FW | eta | 14 | A*b_hat | -0.005021 | 0.010971 |
| RL | redistribution_stage1_FW | eta | 15 | A*b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_FW | eta | 16 | A*yesterday_step_count | -0.008208 | 0.018576 |
| RL | redistribution_stage1_FW | eta | 17 | A*prior2hour_step_count | -0.001194 | 0.013051 |
| RL | redistribution_stage1_FW | eta | 18 | A*walk_interaction_7d | -0.047853 | 0.024143 |
| RL | redistribution_stage1_FW | eta | 19 | A*slot_pm | 0.001957 | 0.017450 |
| RL | redistribution_stage1_PJ | eta | 0 | intercept | 0.131858 | 0.026674 |
| RL | redistribution_stage1_PJ | eta | 1 | E_w | -0.013278 | 0.012199 |
| RL | redistribution_stage1_PJ | eta | 2 | b_hat | 0.033261 | 0.013678 |
| RL | redistribution_stage1_PJ | eta | 3 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_PJ | eta | 4 | M_Y_anticipated_affect_ewma | -0.097926 | 0.024073 |
| RL | redistribution_stage1_PJ | eta | 5 | M_Y_fourSC_ewma | -0.014326 | 0.019232 |
| RL | redistribution_stage1_PJ | eta | 6 | M_E_pageview_ewma | 0.014877 | 0.001875 |
| RL | redistribution_stage1_PJ | eta | 7 | M_E_fitbit_wear_ewma | 0.036625 | 0.014266 |
| RL | redistribution_stage1_PJ | eta | 8 | M_E_survey_complete_ewma | 0.152354 | 0.011489 |
| RL | redistribution_stage1_PJ | eta | 9 | yesterday_step_count | 0.017498 | 0.019120 |
| RL | redistribution_stage1_PJ | eta | 10 | prior2hour_step_count | 0.026826 | 0.004530 |
| RL | redistribution_stage1_PJ | eta | 11 | walk_interaction_7d | 0.191081 | 0.032639 |
| RL | redistribution_stage1_PJ | eta | 12 | A | -0.008552 | 0.016459 |
| RL | redistribution_stage1_PJ | eta | 13 | A*E_w | 0.012951 | 0.014123 |
| RL | redistribution_stage1_PJ | eta | 14 | A*b_hat | -0.000959 | 0.023360 |
| RL | redistribution_stage1_PJ | eta | 15 | A*b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_PJ | eta | 16 | A*yesterday_step_count | 0.004791 | 0.024950 |
| RL | redistribution_stage1_PJ | eta | 17 | A*prior2hour_step_count | -0.004400 | 0.010870 |
| RL | redistribution_stage1_PJ | eta | 18 | A*walk_interaction_7d | -0.024013 | 0.019893 |
| RL | redistribution_stage1_PJ | eta | 19 | A*slot_pm | -0.006949 | 0.017929 |
| RL | redistribution_stage1_SC | eta | 0 | intercept | -0.018824 | 0.220666 |
| RL | redistribution_stage1_SC | eta | 1 | weekday_vs_weekend | -0.006719 | 0.024874 |
| RL | redistribution_stage1_SC | eta | 2 | slot_pm | -0.079543 | 0.083368 |
| RL | redistribution_stage1_SC | eta | 3 | E_w | -0.084457 | 0.068734 |
| RL | redistribution_stage1_SC | eta | 4 | b_hat | 0.024553 | 0.041062 |
| RL | redistribution_stage1_SC | eta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_SC | eta | 6 | yesterday_step_count | 0.522588 | 0.031567 |
| RL | redistribution_stage1_SC | eta | 7 | prior2hour_step_count | 0.288907 | 0.027643 |
| RL | redistribution_stage1_SC | eta | 8 | walk_interaction_7d | 0.250246 | 0.043380 |
| RL | redistribution_stage1_SC | eta | 9 | A | -0.080746 | 0.016881 |
| RL | redistribution_stage1_SC | eta | 10 | A*slot_pm | 0.045560 | 0.022494 |
| RL | redistribution_stage1_PV | eta | 0 | intercept | -2.865945 | 0.492975 |
| RL | redistribution_stage1_PV | eta | 1 | weekday_vs_weekend | -0.083475 | 0.143555 |
| RL | redistribution_stage1_PV | eta | 2 | slot_pm | -0.099210 | 0.215748 |
| RL | redistribution_stage1_PV | eta | 3 | E_w | 0.020584 | 0.224398 |
| RL | redistribution_stage1_PV | eta | 4 | b_hat | 0.023320 | 0.449875 |
| RL | redistribution_stage1_PV | eta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_PV | eta | 6 | yesterday_step_count | 0.049160 | 0.187439 |
| RL | redistribution_stage1_PV | eta | 7 | prior2hour_step_count | 0.089397 | 0.051111 |
| RL | redistribution_stage1_PV | eta | 8 | walk_interaction_7d | 1.125516 | 0.356562 |
| RL | redistribution_stage1_PV | eta | 9 | A | 0.493171 | 0.372317 |
| RL | redistribution_stage1_PV | eta | 10 | A*slot_pm | 0.071064 | 0.115433 |
| RL | redistribution_stage2_v4 | eta | 0 | redistribution_stage2_v4_coef_0 | -0.061102 | 0.004280 |
| RL | redistribution_stage2_v4 | eta | 1 | redistribution_stage2_v4_coef_1 | -0.010184 | 0.000119 |
| RL | redistribution_stage2_v4 | eta | 2 | redistribution_stage2_v4_coef_2 | -0.031054 | 0.001245 |
| RL | redistribution_stage2_v4 | eta | 3 | redistribution_stage2_v4_coef_3 | 0.057310 | 0.002347 |
| RL | redistribution_stage2_v4 | eta | 4 | redistribution_stage2_v4_coef_4 | 0.000000 | 1.000000 |
| RL | redistribution_stage2_v4 | eta | 5 | redistribution_stage2_v4_coef_5 | 0.083875 | 0.003528 |
| RL | redistribution_stage2_v4 | eta | 6 | redistribution_stage2_v4_coef_6 | 0.015766 | 0.003946 |
| RL | redistribution_stage2_v4 | eta | 7 | redistribution_stage2_v4_coef_7 | 0.003102 | 0.002516 |
| RL | redistribution_stage2_v4 | eta | 8 | redistribution_stage2_v4_coef_8 | -0.073385 | 0.004981 |
| RL | redistribution_stage2_v4 | eta | 9 | redistribution_stage2_v4_coef_9 | 0.043324 | 0.003616 |
| RL | redistribution_stage2_v4 | eta | 10 | redistribution_stage2_v4_coef_10 | -0.058875 | 0.004806 |
| RL | redistribution_stage2_v4 | eta | 11 | redistribution_stage2_v4_coef_11 | -0.053939 | 0.009276 |
| RL | redistribution_stage2_v4 | eta | 12 | redistribution_stage2_v4_coef_12 | -0.033291 | 0.011436 |
| RL | redistribution_stage2_v4 | eta | 13 | redistribution_stage2_v4_coef_13 | -0.011950 | 0.002889 |
| RL | redistribution_stage2_v4 | eta | 14 | redistribution_stage2_v4_coef_14 | 0.031441 | 0.000378 |
| RL | redistribution_stage2_v4 | eta | 15 | redistribution_stage2_v4_coef_15 | 0.239105 | 0.003433 |
| RL | redistribution_stage2_v4 | eta | 16 | redistribution_stage2_v4_coef_16 | -0.045964 | 0.005181 |
| RL | redistribution_stage2_v4 | eta | 17 | redistribution_stage2_v4_coef_17 | 0.092550 | 0.002026 |
| RL | redistribution_stage2_v4_cae | eta | 0 | redistribution_stage2_v4_cae_coef_0 | -0.036894 | 0.002077 |
| RL | redistribution_stage2_v4_cae | eta | 1 | redistribution_stage2_v4_cae_coef_1 | -0.006149 | 5.769752e-05 |
| RL | redistribution_stage2_v4_cae | eta | 2 | redistribution_stage2_v4_cae_coef_2 | 0.007463 | 0.000672 |
| RL | redistribution_stage2_v4_cae | eta | 3 | redistribution_stage2_v4_cae_coef_3 | 0.055283 | 0.001072 |
| RL | redistribution_stage2_v4_cae | eta | 4 | redistribution_stage2_v4_cae_coef_4 | 0.000000 | 1.000000 |
| RL | redistribution_stage2_v4_cae | eta | 5 | redistribution_stage2_v4_cae_coef_5 | 0.087992 | 0.002526 |
| RL | redistribution_stage2_v4_cae | eta | 6 | redistribution_stage2_v4_cae_coef_6 | 0.011668 | 0.002523 |
| RL | redistribution_stage2_v4_cae | eta | 7 | redistribution_stage2_v4_cae_coef_7 | -0.004164 | 0.001299 |
| RL | redistribution_stage2_v4_cae | eta | 8 | redistribution_stage2_v4_cae_coef_8 | -0.051993 | 0.003199 |
| RL | redistribution_stage2_v4_cae | eta | 9 | redistribution_stage2_v4_cae_coef_9 | 0.004150 | 0.001712 |
| RL | redistribution_stage2_v4_cae | eta | 10 | redistribution_stage2_v4_cae_coef_10 | -0.080348 | 0.002126 |
| RL | redistribution_stage2_v4_cae | eta | 11 | redistribution_stage2_v4_cae_coef_11 | -0.064352 | 0.004032 |
| RL | redistribution_stage2_v4_cae | eta | 12 | redistribution_stage2_v4_cae_coef_12 | -0.066862 | 0.005609 |
| RL | redistribution_stage2_v4_cae | eta | 13 | redistribution_stage2_v4_cae_coef_13 | 0.001779 | 0.001800 |
| RL | redistribution_stage2_v4_cae | eta | 14 | redistribution_stage2_v4_cae_coef_14 | -0.026103 | 0.000235 |
| RL | redistribution_stage2_v4_cae | eta | 15 | redistribution_stage2_v4_cae_coef_15 | 0.137671 | 0.001696 |
| RL | redistribution_stage2_v4_cae | eta | 16 | redistribution_stage2_v4_cae_coef_16 | 0.091969 | 0.003065 |
| RL | redistribution_stage2_v4_cae | eta | 17 | redistribution_stage2_v4_cae_coef_17 | 0.136875 | 0.000808 |
| RL | q_no_td_modify | beta | 0 | intercept | 0.096594 | 0.120515 |
| RL | q_no_td_modify | beta | 1 | weekday_vs_weekend | -0.048600 | 0.064909 |
| RL | q_no_td_modify | beta | 2 | slot_pm | -0.002671 | 0.002843 |
| RL | q_no_td_modify | beta | 3 | E_w | 0.010443 | 0.039179 |
| RL | q_no_td_modify | beta | 4 | b_hat | 1.161304 | 0.064308 |
| RL | q_no_td_modify | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify | beta | 6 | M_Y_anticipated_affect_ewma | 0.261508 | 0.008112 |
| RL | q_no_td_modify | beta | 7 | M_Y_fourSC_ewma | -0.023429 | 0.002753 |
| RL | q_no_td_modify | beta | 8 | M_E_pageview_ewma | 0.002590 | 0.000310 |
| RL | q_no_td_modify | beta | 9 | M_E_fitbit_wear_ewma | -0.107483 | 0.006141 |
| RL | q_no_td_modify | beta | 10 | M_E_survey_complete_ewma | -0.024649 | 0.007588 |
| RL | q_no_td_modify | beta | 11 | yesterday_step_count | -0.030401 | 0.003128 |
| RL | q_no_td_modify | beta | 12 | prior2hour_step_count | -0.012228 | 0.000864 |
| RL | q_no_td_modify | beta | 13 | walk_interaction_7d | -0.083887 | 0.019214 |
| RL | q_no_td_modify | beta | 14 | A | 0.012281 | 0.002378 |
| RL | q_no_td_modify | beta | 15 | A*E_w | -0.007001 | 0.002482 |
| RL | q_no_td_modify | beta | 16 | A*b_hat | 0.009457 | 0.000944 |
| RL | q_no_td_modify | beta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify | beta | 18 | A*yesterday_step_count | 0.000551 | 0.002057 |
| RL | q_no_td_modify | beta | 19 | A*prior2hour_step_count | 0.004051 | 0.000485 |
| RL | q_no_td_modify | beta | 20 | A*walk_interaction_7d | -0.006705 | 0.001423 |
| RL | q_no_td_modify | beta | 21 | A*weekday_vs_weekend | 0.009843 | 0.006098 |
| RL | q_no_td_modify | beta | 22 | A*slot_pm | 0.000426 | 0.001952 |
| RL | q_no_td_modify_g09 | beta | 0 | intercept | 0.137071 | 0.203863 |
| RL | q_no_td_modify_g09 | beta | 1 | weekday_vs_weekend | -0.050444 | 0.207164 |
| RL | q_no_td_modify_g09 | beta | 2 | slot_pm | -0.001254 | 0.008979 |
| RL | q_no_td_modify_g09 | beta | 3 | E_w | 0.015354 | 0.074843 |
| RL | q_no_td_modify_g09 | beta | 4 | b_hat | 1.560218 | 0.099597 |
| RL | q_no_td_modify_g09 | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify_g09 | beta | 6 | M_Y_anticipated_affect_ewma | 0.444104 | 0.020761 |
| RL | q_no_td_modify_g09 | beta | 7 | M_Y_fourSC_ewma | -0.029108 | 0.005125 |
| RL | q_no_td_modify_g09 | beta | 8 | M_E_pageview_ewma | 0.005089 | 0.000545 |
| RL | q_no_td_modify_g09 | beta | 9 | M_E_fitbit_wear_ewma | -0.181134 | 0.012212 |
| RL | q_no_td_modify_g09 | beta | 10 | M_E_survey_complete_ewma | -0.036463 | 0.017980 |
| RL | q_no_td_modify_g09 | beta | 11 | yesterday_step_count | -0.039104 | 0.005788 |
| RL | q_no_td_modify_g09 | beta | 12 | prior2hour_step_count | -0.017013 | 0.001699 |
| RL | q_no_td_modify_g09 | beta | 13 | walk_interaction_7d | -0.112195 | 0.033084 |
| RL | q_no_td_modify_g09 | beta | 14 | A | 0.016617 | 0.003913 |
| RL | q_no_td_modify_g09 | beta | 15 | A*E_w | -0.010699 | 0.004850 |
| RL | q_no_td_modify_g09 | beta | 16 | A*b_hat | 0.016227 | 0.001941 |
| RL | q_no_td_modify_g09 | beta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify_g09 | beta | 18 | A*yesterday_step_count | 0.000647 | 0.003818 |
| RL | q_no_td_modify_g09 | beta | 19 | A*prior2hour_step_count | 0.005875 | 0.000890 |
| RL | q_no_td_modify_g09 | beta | 20 | A*walk_interaction_7d | -0.008095 | 0.003131 |
| RL | q_no_td_modify_g09 | beta | 21 | A*weekday_vs_weekend | 0.012534 | 0.012563 |
| RL | q_no_td_modify_g09 | beta | 22 | A*slot_pm | 0.002206 | 0.003670 |
| RL | q_redistribution_v4 | beta | 0 | intercept | 0.407036 | 0.502005 |
| RL | q_redistribution_v4 | beta | 1 | weekday_vs_weekend | -0.009829 | 0.024180 |
| RL | q_redistribution_v4 | beta | 2 | slot_pm | 0.002366 | 0.001086 |
| RL | q_redistribution_v4 | beta | 3 | E_w | -0.506571 | 0.152557 |
| RL | q_redistribution_v4 | beta | 4 | b_hat | 1.699743 | 0.275001 |
| RL | q_redistribution_v4 | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4 | beta | 6 | M_Y_anticipated_affect_ewma | 0.205171 | 0.013819 |
| RL | q_redistribution_v4 | beta | 7 | M_Y_fourSC_ewma | -0.027513 | 0.017559 |
| RL | q_redistribution_v4 | beta | 8 | M_E_pageview_ewma | -0.004759 | 0.004583 |
| RL | q_redistribution_v4 | beta | 9 | M_E_fitbit_wear_ewma | -0.070378 | 0.028266 |
| RL | q_redistribution_v4 | beta | 10 | M_E_survey_complete_ewma | 0.056793 | 0.015779 |
| RL | q_redistribution_v4 | beta | 11 | yesterday_step_count | -0.034864 | 0.028559 |
| RL | q_redistribution_v4 | beta | 12 | prior2hour_step_count | -0.021650 | 0.008375 |
| RL | q_redistribution_v4 | beta | 13 | walk_interaction_7d | -0.128965 | 0.097122 |
| RL | q_redistribution_v4 | beta | 14 | A | 0.004706 | 0.055221 |
| RL | q_redistribution_v4 | beta | 15 | A*E_w | 0.001346 | 0.021272 |
| RL | q_redistribution_v4 | beta | 16 | A*b_hat | -0.006361 | 0.002278 |
| RL | q_redistribution_v4 | beta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4 | beta | 18 | A*yesterday_step_count | -0.000228 | 0.001755 |
| RL | q_redistribution_v4 | beta | 19 | A*prior2hour_step_count | -9.855514e-05 | 0.002829 |
| RL | q_redistribution_v4 | beta | 20 | A*walk_interaction_7d | -0.022008 | 0.010600 |
| RL | q_redistribution_v4 | beta | 21 | A*weekday_vs_weekend | 0.022739 | 0.043951 |
| RL | q_redistribution_v4 | beta | 22 | A*slot_pm | 0.004990 | 0.004924 |
| RL | q_redistribution_v4_cae | beta | 0 | intercept | 0.095109 | 0.312648 |
| RL | q_redistribution_v4_cae | beta | 1 | weekday_vs_weekend | -0.048088 | 0.022292 |
| RL | q_redistribution_v4_cae | beta | 2 | slot_pm | -0.007584 | 0.001483 |
| RL | q_redistribution_v4_cae | beta | 3 | E_w | 0.034121 | 0.095078 |
| RL | q_redistribution_v4_cae | beta | 4 | b_hat | 1.616807 | 0.169017 |
| RL | q_redistribution_v4_cae | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae | beta | 6 | M_Y_anticipated_affect_ewma | 0.204834 | 0.011379 |
| RL | q_redistribution_v4_cae | beta | 7 | M_Y_fourSC_ewma | -0.016794 | 0.008319 |
| RL | q_redistribution_v4_cae | beta | 8 | M_E_pageview_ewma | -0.004495 | 0.003205 |
| RL | q_redistribution_v4_cae | beta | 9 | M_E_fitbit_wear_ewma | -0.102533 | 0.016523 |
| RL | q_redistribution_v4_cae | beta | 10 | M_E_survey_complete_ewma | 0.030493 | 0.008066 |
| RL | q_redistribution_v4_cae | beta | 11 | yesterday_step_count | -0.038337 | 0.013030 |
| RL | q_redistribution_v4_cae | beta | 12 | prior2hour_step_count | -0.018393 | 0.004200 |
| RL | q_redistribution_v4_cae | beta | 13 | walk_interaction_7d | -0.163238 | 0.052417 |
| RL | q_redistribution_v4_cae | beta | 14 | A | 0.004512 | 0.020796 |
| RL | q_redistribution_v4_cae | beta | 15 | A*E_w | -0.000258 | 0.007054 |
| RL | q_redistribution_v4_cae | beta | 16 | A*b_hat | 0.001859 | 0.001490 |
| RL | q_redistribution_v4_cae | beta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae | beta | 18 | A*yesterday_step_count | 0.001708 | 0.002299 |
| RL | q_redistribution_v4_cae | beta | 19 | A*prior2hour_step_count | 0.001807 | 0.000989 |
| RL | q_redistribution_v4_cae | beta | 20 | A*walk_interaction_7d | -0.006287 | 0.004338 |
| RL | q_redistribution_v4_cae | beta | 21 | A*weekday_vs_weekend | 0.019588 | 0.015223 |
| RL | q_redistribution_v4_cae | beta | 22 | A*slot_pm | 0.003506 | 0.003118 |
| RL | q_redistribution_v4_cae_g0 | beta | 0 | intercept | 0.076133 | 0.081567 |
| RL | q_redistribution_v4_cae_g0 | beta | 1 | weekday_vs_weekend | -0.051191 | 0.255303 |
| RL | q_redistribution_v4_cae_g0 | beta | 2 | slot_pm | -0.010402 | 0.005164 |
| RL | q_redistribution_v4_cae_g0 | beta | 3 | E_w | 0.016450 | 0.048616 |
| RL | q_redistribution_v4_cae_g0 | beta | 4 | b_hat | 0.819510 | 0.048979 |
| RL | q_redistribution_v4_cae_g0 | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae_g0 | beta | 6 | M_Y_anticipated_affect_ewma | -0.108352 | 0.016002 |
| RL | q_redistribution_v4_cae_g0 | beta | 7 | M_Y_fourSC_ewma | -0.004414 | 0.009612 |
| RL | q_redistribution_v4_cae_g0 | beta | 8 | M_E_pageview_ewma | -0.007794 | 0.003545 |
| RL | q_redistribution_v4_cae_g0 | beta | 9 | M_E_fitbit_wear_ewma | 0.021091 | 0.018315 |
| RL | q_redistribution_v4_cae_g0 | beta | 10 | M_E_survey_complete_ewma | 0.053092 | 0.018078 |
| RL | q_redistribution_v4_cae_g0 | beta | 11 | yesterday_step_count | -0.020443 | 0.011410 |
| RL | q_redistribution_v4_cae_g0 | beta | 12 | prior2hour_step_count | -0.009937 | 0.004171 |
| RL | q_redistribution_v4_cae_g0 | beta | 13 | walk_interaction_7d | -0.083573 | 0.030028 |
| RL | q_redistribution_v4_cae_g0 | beta | 14 | A | -0.002986 | 0.010191 |
| RL | q_redistribution_v4_cae_g0 | beta | 15 | A*E_w | 0.005990 | 0.007194 |
| RL | q_redistribution_v4_cae_g0 | beta | 16 | A*b_hat | -0.009530 | 0.003112 |
| RL | q_redistribution_v4_cae_g0 | beta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae_g0 | beta | 18 | A*yesterday_step_count | 0.001905 | 0.004842 |
| RL | q_redistribution_v4_cae_g0 | beta | 19 | A*prior2hour_step_count | -0.001464 | 0.001549 |
| RL | q_redistribution_v4_cae_g0 | beta | 20 | A*walk_interaction_7d | -0.004712 | 0.004708 |
| RL | q_redistribution_v4_cae_g0 | beta | 21 | A*weekday_vs_weekend | 0.014074 | 0.015472 |
| RL | q_redistribution_v4_cae_g0 | beta | 22 | A*slot_pm | 0.001303 | 0.005905 |

## Joint Modified-TD Priors

| prior_family | model | block | index | feature | prior_mean | prior_variance |
| --- | --- | --- | --- | --- | --- | --- |
| Joint Modified TD | q_td_modify_joint | eta | 0 | eta_intercept | 0.684247 | 0.152871 |
| Joint Modified TD | q_td_modify_joint | eta | 1 | eta_E_w | -0.107665 | 0.091063 |
| Joint Modified TD | q_td_modify_joint | eta | 2 | eta_b_hat | -0.348672 | 0.092023 |
| Joint Modified TD | q_td_modify_joint | eta | 3 | eta_b_tilde | 0.000000 | 1.000000 |
| Joint Modified TD | q_td_modify_joint | beta | 4 | beta_intercept | 0.580179 | 0.149095 |
| Joint Modified TD | q_td_modify_joint | beta | 5 | beta_weekday_vs_weekend | -0.087699 | 0.168254 |
| Joint Modified TD | q_td_modify_joint | beta | 6 | beta_slot_pm | 0.108520 | 0.004078 |
| Joint Modified TD | q_td_modify_joint | beta | 7 | beta_E_w | -0.064680 | 0.064912 |
| Joint Modified TD | q_td_modify_joint | beta | 8 | beta_b_hat | 0.073963 | 0.076892 |
| Joint Modified TD | q_td_modify_joint | beta | 9 | beta_b_tilde | 0.000000 | 1.000000 |
| Joint Modified TD | q_td_modify_joint | beta | 10 | beta_M_Y_anticipated_affect_ewma | 0.717354 | 0.019854 |
| Joint Modified TD | q_td_modify_joint | beta | 11 | beta_M_Y_fourSC_ewma | -0.026302 | 0.004992 |
| Joint Modified TD | q_td_modify_joint | beta | 12 | beta_M_E_pageview_ewma | 0.009380 | 0.001231 |
| Joint Modified TD | q_td_modify_joint | beta | 13 | beta_M_E_fitbit_wear_ewma | -0.314441 | 0.009423 |
| Joint Modified TD | q_td_modify_joint | beta | 14 | beta_M_E_survey_complete_ewma | -0.057534 | 0.014093 |
| Joint Modified TD | q_td_modify_joint | beta | 15 | beta_yesterday_step_count | -0.005074 | 0.003711 |
| Joint Modified TD | q_td_modify_joint | beta | 16 | beta_prior2hour_step_count | -0.009851 | 0.001460 |
| Joint Modified TD | q_td_modify_joint | beta | 17 | beta_walk_interaction_7d | -0.007043 | 0.012896 |
| Joint Modified TD | q_td_modify_joint | beta | 18 | beta_A | 0.026787 | 0.002588 |
| Joint Modified TD | q_td_modify_joint | beta | 19 | beta_A*E_w | -0.011506 | 0.003259 |
| Joint Modified TD | q_td_modify_joint | beta | 20 | beta_A*b_hat | -0.057446 | 0.002047 |
| Joint Modified TD | q_td_modify_joint | beta | 21 | beta_A*b_tilde | 0.000000 | 1.000000 |
| Joint Modified TD | q_td_modify_joint | beta | 22 | beta_A*yesterday_step_count | 0.000914 | 0.002195 |
| Joint Modified TD | q_td_modify_joint | beta | 23 | beta_A*prior2hour_step_count | 0.002102 | 0.000982 |
| Joint Modified TD | q_td_modify_joint | beta | 24 | beta_A*walk_interaction_7d | 0.005617 | 0.002842 |
| Joint Modified TD | q_td_modify_joint | beta | 25 | beta_A*weekday_vs_weekend | -0.004266 | 0.010551 |
| Joint Modified TD | q_td_modify_joint | beta | 26 | beta_A*slot_pm | -0.015371 | 0.002699 |

## Pooled PF Regression Coefficients

Coefficients are from the all-user stacked ridge fits used as PF prior means. `p_value` uses ridge sandwich standard errors and is approximate because ridge shrinks coefficients. `identified=False` marks zero-variance design columns; SE / p-values are omitted for those rows.

| model | outcome | index | feature | coefficient | identified | feature_std | std_error | t_stat | p_value | significant_0.05 | significant_0.01 | n_obs | n_features | ridge_alpha | residual_sigma2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fourSC | 4hour_step_norm | 0 | intercept | -0.155474 | False | 0.000000 |  |  |  | False | False | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 1 | stepCountNext4HourLag1 | 0.018640 | True | 0.883720 | 0.018983 | 0.981913 | 0.326202 | False | False | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 2 | yesterdayStepCount | 0.748945 | True | 0.753771 | 0.030185 | 24.811485 | 1.729590e-126 | True | True | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 3 | prior2HourStepCount | 0.177527 | True | 0.939204 | 0.018082 | 9.817636 | 1.698447e-22 | True | True | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 4 | activitySuggestionInteractLast7Days | 0.090100 | True | 0.352015 | 0.031653 | 2.846492 | 0.004443 | True | True | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 5 | isWeekend | 0.016251 | True | 0.374422 | 0.029473 | 0.551366 | 0.581414 | False | False | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 6 | decisionTimeSlot | -0.094425 | True | 0.496750 | 0.031686 | -2.980016 | 0.002900 | True | True | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 7 | perceivedUtilityLastWeek | 0.022994 | True | 0.598624 | 0.027949 | 0.822733 | 0.410709 | False | False | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 8 | caeAverageLastWeek | -0.020388 | True | 0.867716 | 0.019002 | -1.072957 | 0.283356 | False | False | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 9 | Ah | -0.008758 | True | 0.499992 | 0.057953 | -0.151124 | 0.879886 | False | False | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 10 | Ah*yesterdayStepCount | 0.131225 | True | 0.610376 | 0.032824 | 3.997798 | 6.509276e-05 | True | True | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 11 | Ah*prior2HourStepCount | -0.013316 | True | 0.677505 | 0.024818 | -0.536532 | 0.591621 | False | False | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 12 | Ah*perceivedUtilityLastWeek | -0.055009 | True | 0.752412 | 0.038942 | -1.412582 | 0.157857 | False | False | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 13 | Ah*caeAverageLastWeek | 0.035281 | True | 0.606781 | 0.027035 | 1.305033 | 0.191957 | False | False | 3997 | 15 | 1.000000 | 0.485050 |
| fourSC | 4hour_step_norm | 14 | Ah*decisionTimeSlot | 0.020014 | True | 0.409364 | 0.044793 | 0.446807 | 0.655039 | False | False | 3997 | 15 | 1.000000 | 0.485050 |
| antic | anticipated_affect_norm | 0 | intercept | 0.364538 | False | 0.000000 |  |  |  | False | False | 1089 | 10 | 1.000000 | 0.048388 |
| antic | anticipated_affect_norm | 1 | anticipated_affect_yesterday | 0.101944 | True | 0.336825 | 0.020966 | 4.862316 | 1.332300e-06 | True | True | 1089 | 10 | 1.000000 | 0.048388 |
| antic | anticipated_affect_norm | 2 | perceived_utility_lastweek | 0.061845 | True | 0.573315 | 0.021563 | 2.868097 | 0.004210 | True | True | 1089 | 10 | 1.000000 | 0.048388 |
| antic | anticipated_affect_norm | 3 | CAE_avg_lastweek | 0.293870 | True | 0.890422 | 0.014323 | 20.517244 | 3.025056e-79 | True | True | 1089 | 10 | 1.000000 | 0.048388 |
| antic | anticipated_affect_norm | 4 | A0_morning | 0.024835 | True | 0.499770 | 0.032675 | 0.760066 | 0.447381 | False | False | 1089 | 10 | 1.000000 | 0.048388 |
| antic | anticipated_affect_norm | 5 | A1_afternoon | 0.057047 | True | 0.499907 | 0.032529 | 1.753716 | 0.079763 | False | False | 1089 | 10 | 1.000000 | 0.048388 |
| antic | anticipated_affect_norm | 6 | A0_morning_by_perceived_utility_lastweek | -0.011584 | True | 0.735212 | 0.024670 | -0.469552 | 0.638770 | False | False | 1089 | 10 | 1.000000 | 0.048388 |
| antic | anticipated_affect_norm | 7 | A1_afternoon_by_perceived_utility_lastweek | -0.033874 | True | 0.745673 | 0.024545 | -1.380058 | 0.167855 | False | False | 1089 | 10 | 1.000000 | 0.048388 |
| antic | anticipated_affect_norm | 8 | A0_morning_by_CAE_avg_lastweek | -0.005805 | True | 0.653840 | 0.016335 | -0.355381 | 0.722374 | False | False | 1089 | 10 | 1.000000 | 0.048388 |
| antic | anticipated_affect_norm | 9 | A1_afternoon_by_CAE_avg_lastweek | -0.006618 | True | 0.618690 | 0.016249 | -0.407315 | 0.683857 | False | False | 1089 | 10 | 1.000000 | 0.048388 |
| CAE | CAE_avg_norm | 0 | intercept | -0.096003 | False | 0.000000 |  |  |  | False | False | 299 | 4 | 1.000000 | 0.155619 |
| CAE | CAE_avg_norm | 1 | CAE_avg_lastweek | 0.872151 | True | 0.974942 | 0.034494 | 25.284044 | 7.971969e-76 | True | True | 299 | 4 | 1.000000 | 0.155619 |
| CAE | CAE_avg_norm | 2 | fourSC_ewma | -0.045210 | True | 0.577828 | 0.039405 | -1.147333 | 0.252174 | False | False | 299 | 4 | 1.000000 | 0.155619 |
| CAE | CAE_avg_norm | 3 | anticipated_affect_ewma | 0.220531 | True | 0.386848 | 0.085039 | 2.593300 | 0.009980 | True | True | 299 | 4 | 1.000000 | 0.155619 |

## Pooled PF GEE Coefficients

Population-averaged GEE fits on the same stacked PF designs, clustered by `ParticipantIdentifier`. `p_value` uses GEE sandwich standard errors with exchangeable working correlation. `identified=False` marks zero-variance design columns; SE / p-values are omitted for those rows. These are for inference/audit only; PF priors still use ridge.

| coefficient | robust_se | z_stat | p_value | significant_0.05 | significant_0.01 | model | outcome | index | feature | identified | feature_std | n_obs | n_clusters | n_features | working_correlation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| -0.102278 |  |  |  | False | False | fourSC | 4hour_step_norm | 0 | intercept | False | 0.000000 | 3997 | 43 | 15 | exchangeable |
| -0.104083 | 0.029580 | -3.518710 | 0.000434 | True | True | fourSC | 4hour_step_norm | 1 | stepCountNext4HourLag1 | True | 0.883720 | 3997 | 43 | 15 | exchangeable |
| 0.213083 | 0.054090 | 3.939435 | 8.167388e-05 | True | True | fourSC | 4hour_step_norm | 2 | yesterdayStepCount | True | 0.753771 | 3997 | 43 | 15 | exchangeable |
| 0.173150 | 0.027538 | 6.287694 | 3.222170e-10 | True | True | fourSC | 4hour_step_norm | 3 | prior2HourStepCount | True | 0.939204 | 3997 | 43 | 15 | exchangeable |
| 0.068062 | 0.049272 | 1.381353 | 0.167170 | False | False | fourSC | 4hour_step_norm | 4 | activitySuggestionInteractLast7Days | True | 0.352015 | 3997 | 43 | 15 | exchangeable |
| 0.019446 | 0.033851 | 0.574450 | 0.565663 | False | False | fourSC | 4hour_step_norm | 5 | isWeekend | True | 0.374422 | 3997 | 43 | 15 | exchangeable |
| -0.113555 | 0.073700 | -1.540766 | 0.123374 | False | False | fourSC | 4hour_step_norm | 6 | decisionTimeSlot | True | 0.496750 | 3997 | 43 | 15 | exchangeable |
| -0.010517 | 0.037151 | -0.283097 | 0.777103 | False | False | fourSC | 4hour_step_norm | 7 | perceivedUtilityLastWeek | True | 0.598624 | 3997 | 43 | 15 | exchangeable |
| 0.010811 | 0.034199 | 0.316131 | 0.751903 | False | False | fourSC | 4hour_step_norm | 8 | caeAverageLastWeek | True | 0.867716 | 3997 | 43 | 15 | exchangeable |
| 0.007163 | 0.047942 | 0.149403 | 0.881235 | False | False | fourSC | 4hour_step_norm | 9 | Ah | True | 0.499992 | 3997 | 43 | 15 | exchangeable |
| 0.025265 | 0.046991 | 0.537656 | 0.590815 | False | False | fourSC | 4hour_step_norm | 10 | Ah*yesterdayStepCount | True | 0.610376 | 3997 | 43 | 15 | exchangeable |
| -0.015349 | 0.035018 | -0.438325 | 0.661151 | False | False | fourSC | 4hour_step_norm | 11 | Ah*prior2HourStepCount | True | 0.677505 | 3997 | 43 | 15 | exchangeable |
| -0.026803 | 0.025226 | -1.062527 | 0.287997 | False | False | fourSC | 4hour_step_norm | 12 | Ah*perceivedUtilityLastWeek | True | 0.752412 | 3997 | 43 | 15 | exchangeable |
| 0.009323 | 0.027219 | 0.342526 | 0.731955 | False | False | fourSC | 4hour_step_norm | 13 | Ah*caeAverageLastWeek | True | 0.606781 | 3997 | 43 | 15 | exchangeable |
| 0.000895 | 0.049171 | 0.018197 | 0.985482 | False | False | fourSC | 4hour_step_norm | 14 | Ah*decisionTimeSlot | True | 0.409364 | 3997 | 43 | 15 | exchangeable |
| 0.430452 |  |  |  | False | False | antic | anticipated_affect_norm | 0 | intercept | False | 0.000000 | 1089 | 41 | 10 | exchangeable |
| 0.039036 | 0.024004 | 1.626256 | 0.103895 | False | False | antic | anticipated_affect_norm | 1 | anticipated_affect_yesterday | True | 0.336825 | 1089 | 41 | 10 | exchangeable |
| 0.033440 | 0.031346 | 1.066791 | 0.286066 | False | False | antic | anticipated_affect_norm | 2 | perceived_utility_lastweek | True | 0.573315 | 1089 | 41 | 10 | exchangeable |
| 0.172551 | 0.035497 | 4.861049 | 1.167656e-06 | True | True | antic | anticipated_affect_norm | 3 | CAE_avg_lastweek | True | 0.890422 | 1089 | 41 | 10 | exchangeable |
| -0.015549 | 0.024120 | -0.644645 | 0.519157 | False | False | antic | anticipated_affect_norm | 4 | A0_morning | True | 0.499770 | 1089 | 41 | 10 | exchangeable |
| 0.020020 | 0.025485 | 0.785536 | 0.432139 | False | False | antic | anticipated_affect_norm | 5 | A1_afternoon | True | 0.499907 | 1089 | 41 | 10 | exchangeable |
| 0.014840 | 0.018397 | 0.806615 | 0.419888 | False | False | antic | anticipated_affect_norm | 6 | A0_morning_by_perceived_utility_lastweek | True | 0.735212 | 1089 | 41 | 10 | exchangeable |
| -0.004806 | 0.019094 | -0.251693 | 0.801279 | False | False | antic | anticipated_affect_norm | 7 | A1_afternoon_by_perceived_utility_lastweek | True | 0.745673 | 1089 | 41 | 10 | exchangeable |
| 0.005968 | 0.010358 | 0.576185 | 0.564490 | False | False | antic | anticipated_affect_norm | 8 | A0_morning_by_CAE_avg_lastweek | True | 0.653840 | 1089 | 41 | 10 | exchangeable |
| -0.013570 | 0.015338 | -0.884731 | 0.376302 | False | False | antic | anticipated_affect_norm | 9 | A1_afternoon_by_CAE_avg_lastweek | True | 0.618690 | 1089 | 41 | 10 | exchangeable |
| -0.070799 |  |  |  | False | False | CAE | CAE_avg_norm | 0 | intercept | False | 0.000000 | 299 | 42 | 4 | exchangeable |
| 0.930287 | 0.033431 | 27.826683 | 2.063204e-170 | True | True | CAE | CAE_avg_norm | 1 | CAE_avg_lastweek | True | 0.974942 | 299 | 42 | 4 | exchangeable |
| -0.034609 | 0.024539 | -1.410350 | 0.158436 | False | False | CAE | CAE_avg_norm | 2 | fourSC_ewma | True | 0.577828 | 299 | 42 | 4 | exchangeable |
| 0.150670 | 0.070762 | 2.129230 | 0.033235 | True | False | CAE | CAE_avg_norm | 3 | anticipated_affect_ewma | True | 0.386848 | 299 | 42 | 4 | exchangeable |

## Pooled RL Q GEE Coefficients

Gaussian GEE on the final fitted-Q regression from pooled FQI (``phi_obs`` vs bootstrap targets), clustered by participant. ``identified=False`` marks structurally unused features with zero design variance (e.g. ``b_tilde``, masked day-6 mediators); SE / p-values are omitted for those rows. RL priors still use ridge-FQI for ``mu_0_micro``; all-zero design columns get ``UNIDENTIFIED_PRIOR_VAR`` instead of the ``MIN_SIGMA2`` floor.

| coefficient | robust_se | z_stat | p_value | significant_0.05 | significant_0.01 | model | outcome | index | feature | identified | feature_std | n_obs | n_clusters | n_features | working_correlation | fqi_iters | ridge_alpha | residual_sigma2 | block |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.099687 |  |  |  | False | False | q_no_td_modify | fqi_target | 0 | intercept | False | 0.000000 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.048347 | 0.027410 | -1.763860 | 0.077756 | False | False | q_no_td_modify | fqi_target | 1 | weekday_vs_weekend | True | 0.372678 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.002271 | 0.010640 | -0.213416 | 0.831003 | False | False | q_no_td_modify | fqi_target | 2 | slot_pm | True | 0.500000 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| 0.009149 | 0.004121 | 2.219942 | 0.026423 | True | False | q_no_td_modify | fqi_target | 3 | E_w | True | 0.601122 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| 1.168390 | 0.004260 | 274.298736 | 0.000000 | True | True | q_no_td_modify | fqi_target | 4 | b_hat | True | 0.927266 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -1.159653e-16 |  |  |  | False | False | q_no_td_modify | fqi_target | 5 | b_tilde | False | 0.000000 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| 0.258898 | 0.010016 | 25.848149 | 2.552541e-147 | True | True | q_no_td_modify | fqi_target | 6 | M_Y_anticipated_affect_ewma | True | 0.357107 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.024469 | 0.003371 | -7.258488 | 3.914418e-13 | True | True | q_no_td_modify | fqi_target | 7 | M_Y_fourSC_ewma | True | 0.937721 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| 0.002341 | 0.001583 | 1.479217 | 0.139082 | False | False | q_no_td_modify | fqi_target | 8 | M_E_pageview_ewma | True | 1.070627 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.106286 | 0.006053 | -17.558836 | 5.090862e-69 | True | True | q_no_td_modify | fqi_target | 9 | M_E_fitbit_wear_ewma | True | 0.444043 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.025566 | 0.004949 | -5.165913 | 2.392681e-07 | True | True | q_no_td_modify | fqi_target | 10 | M_E_survey_complete_ewma | True | 0.403344 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.029556 | 0.001807 | -16.359123 | 3.744799e-60 | True | True | q_no_td_modify | fqi_target | 11 | yesterday_step_count | True | 1.067725 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.015915 | 0.005242 | -3.036133 | 0.002396 | True | True | q_no_td_modify | fqi_target | 12 | prior2hour_step_count | True | 0.911471 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.087175 | 0.008361 | -10.426217 | 1.882337e-25 | True | True | q_no_td_modify | fqi_target | 13 | walk_interaction_7d | True | 0.341588 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| 0.011506 | 0.016087 | 0.715209 | 0.474480 | False | False | q_no_td_modify | fqi_target | 14 | A | True | 0.499919 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.006490 | 0.008376 | -0.774791 | 0.438463 | False | False | q_no_td_modify | fqi_target | 15 | A*E_w | True | 0.755734 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| 0.008896 | 0.007264 | 1.224671 | 0.220699 | False | False | q_no_td_modify | fqi_target | 16 | A*b_hat | True | 0.648567 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -2.640832e-17 |  |  |  | False | False | q_no_td_modify | fqi_target | 17 | A*b_tilde | False | 0.000000 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| 0.001788 | 0.002267 | 0.788868 | 0.430189 | False | False | q_no_td_modify | fqi_target | 18 | A*yesterday_step_count | True | 0.783006 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| 0.003805 | 0.003802 | 1.000774 | 0.316936 | False | False | q_no_td_modify | fqi_target | 19 | A*prior2hour_step_count | True | 0.646943 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.005463 | 0.015468 | -0.353192 | 0.723944 | False | False | q_no_td_modify | fqi_target | 20 | A*walk_interaction_7d | True | 0.319545 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| 0.010192 | 0.027915 | 0.365120 | 0.715022 | False | False | q_no_td_modify | fqi_target | 21 | A*weekday_vs_weekend | True | 0.281550 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
| -0.001494 | 0.010170 | -0.146883 | 0.883224 | False | False | q_no_td_modify | fqi_target | 22 | A*slot_pm | True | 0.428683 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029014 | beta |
