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
| RL | reward_shaping | eta | 0 | intercept | 7.479106e-05 | 0.009267 |
| RL | reward_shaping | eta | 1 | weekday_vs_weekend | 1.246518e-05 | 0.000257 |
| RL | reward_shaping | eta | 2 | slot_pm | 3.739553e-05 | 0.002317 |
| RL | reward_shaping | eta | 3 | E_w | 0.050884 | 0.002208 |
| RL | reward_shaping | eta | 4 | b_hat | 0.062552 | 0.003463 |
| RL | reward_shaping | eta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | reward_shaping | eta | 6 | M_Y_anticipated_affect_ewma | 0.076012 | 0.005820 |
| RL | reward_shaping | eta | 7 | M_Y_fourSC_ewma | 0.003420 | 0.005374 |
| RL | reward_shaping | eta | 8 | M_E_pageview_ewma | 0.003129 | 0.003548 |
| RL | reward_shaping | eta | 9 | M_E_fitbit_wear_ewma | -0.017050 | 0.005490 |
| RL | reward_shaping | eta | 10 | M_E_survey_complete_ewma | 0.025127 | 0.004130 |
| RL | reward_shaping | eta | 11 | yesterday_step_count | -0.000277 | 0.009285 |
| RL | reward_shaping | eta | 12 | prior2hour_step_count | -0.029060 | 0.011365 |
| RL | reward_shaping | eta | 13 | walk_interaction_7d | -0.015683 | 0.011448 |
| RL | redistribution_stage1_AA | eta | 0 | intercept | 0.149133 | 0.012891 |
| RL | redistribution_stage1_AA | eta | 1 | E_w | 0.004511 | 0.002047 |
| RL | redistribution_stage1_AA | eta | 2 | b_hat | 0.097451 | 0.002745 |
| RL | redistribution_stage1_AA | eta | 3 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_AA | eta | 4 | M_Y_anticipated_affect_ewma | 0.213933 | 0.002322 |
| RL | redistribution_stage1_AA | eta | 5 | M_Y_fourSC_ewma | -0.009340 | 0.001988 |
| RL | redistribution_stage1_AA | eta | 6 | M_E_pageview_ewma | -0.003283 | 0.000503 |
| RL | redistribution_stage1_AA | eta | 7 | M_E_fitbit_wear_ewma | -0.009786 | 0.001028 |
| RL | redistribution_stage1_AA | eta | 8 | M_E_survey_complete_ewma | -0.037334 | 0.001029 |
| RL | redistribution_stage1_AA | eta | 9 | yesterday_step_count | 0.014310 | 0.001109 |
| RL | redistribution_stage1_AA | eta | 10 | prior2hour_step_count | 0.009978 | 0.000458 |
| RL | redistribution_stage1_AA | eta | 11 | walk_interaction_7d | 0.030662 | 0.001545 |
| RL | redistribution_stage1_AA | eta | 12 | weekday_vs_weekend | -0.017958 | 0.000506 |
| RL | redistribution_stage1_AA | eta | 13 | A | 0.004817 | 0.001066 |
| RL | redistribution_stage1_AA | eta | 14 | A*E_w | -0.000184 | 0.000913 |
| RL | redistribution_stage1_AA | eta | 15 | A*b_hat | 0.001041 | 0.001873 |
| RL | redistribution_stage1_AA | eta | 16 | A*b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_AA | eta | 17 | A*yesterday_step_count | -0.004232 | 0.002203 |
| RL | redistribution_stage1_AA | eta | 18 | A*prior2hour_step_count | 0.008021 | 0.000651 |
| RL | redistribution_stage1_AA | eta | 19 | A*walk_interaction_7d | -0.000291 | 0.000962 |
| RL | redistribution_stage1_AA | eta | 20 | A*slot_pm | 0.001012 | 0.001178 |
| RL | redistribution_stage1_FW | eta | 0 | intercept | 0.190906 | 0.041738 |
| RL | redistribution_stage1_FW | eta | 1 | E_w | 0.033786 | 0.010863 |
| RL | redistribution_stage1_FW | eta | 2 | b_hat | 0.017133 | 0.011830 |
| RL | redistribution_stage1_FW | eta | 3 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_FW | eta | 4 | M_Y_anticipated_affect_ewma | -0.080567 | 0.018594 |
| RL | redistribution_stage1_FW | eta | 5 | M_Y_fourSC_ewma | -0.047799 | 0.017518 |
| RL | redistribution_stage1_FW | eta | 6 | M_E_pageview_ewma | 0.007078 | 0.002380 |
| RL | redistribution_stage1_FW | eta | 7 | M_E_fitbit_wear_ewma | 0.228352 | 0.017906 |
| RL | redistribution_stage1_FW | eta | 8 | M_E_survey_complete_ewma | -0.039094 | 0.009778 |
| RL | redistribution_stage1_FW | eta | 9 | yesterday_step_count | 0.050442 | 0.006299 |
| RL | redistribution_stage1_FW | eta | 10 | prior2hour_step_count | -0.001260 | 0.005785 |
| RL | redistribution_stage1_FW | eta | 11 | walk_interaction_7d | 0.085177 | 0.022990 |
| RL | redistribution_stage1_FW | eta | 12 | weekday_vs_weekend | -0.020263 | 0.008061 |
| RL | redistribution_stage1_FW | eta | 13 | A | 0.042607 | 0.014446 |
| RL | redistribution_stage1_FW | eta | 14 | A*E_w | -0.015399 | 0.008399 |
| RL | redistribution_stage1_FW | eta | 15 | A*b_hat | -0.003902 | 0.011412 |
| RL | redistribution_stage1_FW | eta | 16 | A*b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_FW | eta | 17 | A*yesterday_step_count | -0.007296 | 0.019320 |
| RL | redistribution_stage1_FW | eta | 18 | A*prior2hour_step_count | -0.004141 | 0.010790 |
| RL | redistribution_stage1_FW | eta | 19 | A*walk_interaction_7d | -0.030096 | 0.023786 |
| RL | redistribution_stage1_FW | eta | 20 | A*slot_pm | -0.005444 | 0.013256 |
| RL | redistribution_stage1_PJ | eta | 0 | intercept | 0.101837 | 0.031382 |
| RL | redistribution_stage1_PJ | eta | 1 | E_w | -0.012759 | 0.012400 |
| RL | redistribution_stage1_PJ | eta | 2 | b_hat | 0.035694 | 0.014181 |
| RL | redistribution_stage1_PJ | eta | 3 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_PJ | eta | 4 | M_Y_anticipated_affect_ewma | -0.108316 | 0.023877 |
| RL | redistribution_stage1_PJ | eta | 5 | M_Y_fourSC_ewma | -0.013484 | 0.020203 |
| RL | redistribution_stage1_PJ | eta | 6 | M_E_pageview_ewma | -0.000169 | 0.003741 |
| RL | redistribution_stage1_PJ | eta | 7 | M_E_fitbit_wear_ewma | 0.034442 | 0.014814 |
| RL | redistribution_stage1_PJ | eta | 8 | M_E_survey_complete_ewma | 0.148713 | 0.010993 |
| RL | redistribution_stage1_PJ | eta | 9 | yesterday_step_count | 0.018051 | 0.017908 |
| RL | redistribution_stage1_PJ | eta | 10 | prior2hour_step_count | 0.028480 | 0.004743 |
| RL | redistribution_stage1_PJ | eta | 11 | walk_interaction_7d | 0.207940 | 0.033852 |
| RL | redistribution_stage1_PJ | eta | 12 | weekday_vs_weekend | -0.009317 | 0.006076 |
| RL | redistribution_stage1_PJ | eta | 13 | A | -0.007926 | 0.016989 |
| RL | redistribution_stage1_PJ | eta | 14 | A*E_w | 0.013110 | 0.013852 |
| RL | redistribution_stage1_PJ | eta | 15 | A*b_hat | -0.000389 | 0.022761 |
| RL | redistribution_stage1_PJ | eta | 16 | A*b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_PJ | eta | 17 | A*yesterday_step_count | 0.005185 | 0.025210 |
| RL | redistribution_stage1_PJ | eta | 18 | A*prior2hour_step_count | -0.005641 | 0.010696 |
| RL | redistribution_stage1_PJ | eta | 19 | A*walk_interaction_7d | -0.016572 | 0.020754 |
| RL | redistribution_stage1_PJ | eta | 20 | A*slot_pm | -0.009962 | 0.017623 |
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
| RL | redistribution_stage1_PV | eta | 0 | intercept | -0.478312 | 0.139565 |
| RL | redistribution_stage1_PV | eta | 1 | weekday_vs_weekend | -0.061429 | 0.080190 |
| RL | redistribution_stage1_PV | eta | 2 | slot_pm | -0.072070 | 0.118638 |
| RL | redistribution_stage1_PV | eta | 3 | E_w | 0.016456 | 0.078813 |
| RL | redistribution_stage1_PV | eta | 4 | b_hat | 0.016899 | 0.142521 |
| RL | redistribution_stage1_PV | eta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | redistribution_stage1_PV | eta | 6 | yesterday_step_count | 0.036371 | 0.080371 |
| RL | redistribution_stage1_PV | eta | 7 | prior2hour_step_count | 0.066206 | 0.028519 |
| RL | redistribution_stage1_PV | eta | 8 | walk_interaction_7d | 0.834407 | 0.163738 |
| RL | redistribution_stage1_PV | eta | 9 | A | 0.366510 | 0.197465 |
| RL | redistribution_stage1_PV | eta | 10 | A*slot_pm | 0.051179 | 0.062588 |
| RL | redistribution_stage2_v4 | eta | 0 | redistribution_stage2_v4_coef_0 | -0.030567 | 0.007237 |
| RL | redistribution_stage2_v4 | eta | 1 | redistribution_stage2_v4_coef_1 | -0.029492 | 0.002713 |
| RL | redistribution_stage2_v4 | eta | 2 | redistribution_stage2_v4_coef_2 | 0.058342 | 0.002217 |
| RL | redistribution_stage2_v4 | eta | 3 | redistribution_stage2_v4_coef_3 | 0.000000 | 1.000000 |
| RL | redistribution_stage2_v4 | eta | 4 | redistribution_stage2_v4_coef_4 | 0.090435 | 0.004128 |
| RL | redistribution_stage2_v4 | eta | 5 | redistribution_stage2_v4_coef_5 | 0.013257 | 0.004703 |
| RL | redistribution_stage2_v4 | eta | 6 | redistribution_stage2_v4_coef_6 | 0.002954 | 0.003322 |
| RL | redistribution_stage2_v4 | eta | 7 | redistribution_stage2_v4_coef_7 | -0.065005 | 0.004201 |
| RL | redistribution_stage2_v4 | eta | 8 | redistribution_stage2_v4_coef_8 | 0.047876 | 0.004108 |
| RL | redistribution_stage2_v4 | eta | 9 | redistribution_stage2_v4_coef_9 | -0.065225 | 0.006429 |
| RL | redistribution_stage2_v4 | eta | 10 | redistribution_stage2_v4_coef_10 | -0.057696 | 0.006934 |
| RL | redistribution_stage2_v4 | eta | 11 | redistribution_stage2_v4_coef_11 | -0.039476 | 0.004230 |
| RL | redistribution_stage2_v4 | eta | 12 | redistribution_stage2_v4_coef_12 | -0.006209 | 0.010474 |
| RL | redistribution_stage2_v4 | eta | 13 | redistribution_stage2_v4_coef_13 | 0.010629 | 0.000446 |
| RL | redistribution_stage2_v4 | eta | 14 | redistribution_stage2_v4_coef_14 | 0.214470 | 0.002527 |
| RL | redistribution_stage2_v4 | eta | 15 | redistribution_stage2_v4_coef_15 | -0.075242 | 0.004315 |
| RL | redistribution_stage2_v4 | eta | 16 | redistribution_stage2_v4_coef_16 | 0.107997 | 0.002653 |
| RL | redistribution_stage2_v4_cae | eta | 0 | redistribution_stage2_v4_cae_coef_0 | -0.033009 | 0.004285 |
| RL | redistribution_stage2_v4_cae | eta | 1 | redistribution_stage2_v4_cae_coef_1 | 0.002797 | 0.001251 |
| RL | redistribution_stage2_v4_cae | eta | 2 | redistribution_stage2_v4_cae_coef_2 | 0.059741 | 0.001224 |
| RL | redistribution_stage2_v4_cae | eta | 3 | redistribution_stage2_v4_cae_coef_3 | 0.000000 | 1.000000 |
| RL | redistribution_stage2_v4_cae | eta | 4 | redistribution_stage2_v4_cae_coef_4 | 0.092347 | 0.004005 |
| RL | redistribution_stage2_v4_cae | eta | 5 | redistribution_stage2_v4_cae_coef_5 | 0.009746 | 0.003295 |
| RL | redistribution_stage2_v4_cae | eta | 6 | redistribution_stage2_v4_cae_coef_6 | 0.004075 | 0.001405 |
| RL | redistribution_stage2_v4_cae | eta | 7 | redistribution_stage2_v4_cae_coef_7 | -0.045198 | 0.002747 |
| RL | redistribution_stage2_v4_cae | eta | 8 | redistribution_stage2_v4_cae_coef_8 | 0.008725 | 0.001595 |
| RL | redistribution_stage2_v4_cae | eta | 9 | redistribution_stage2_v4_cae_coef_9 | -0.046305 | 0.004681 |
| RL | redistribution_stage2_v4_cae | eta | 10 | redistribution_stage2_v4_cae_coef_10 | -0.044779 | 0.002006 |
| RL | redistribution_stage2_v4_cae | eta | 11 | redistribution_stage2_v4_cae_coef_11 | -0.038625 | 0.002183 |
| RL | redistribution_stage2_v4_cae | eta | 12 | redistribution_stage2_v4_cae_coef_12 | -0.014182 | 0.004481 |
| RL | redistribution_stage2_v4_cae | eta | 13 | redistribution_stage2_v4_cae_coef_13 | -0.050078 | 0.000324 |
| RL | redistribution_stage2_v4_cae | eta | 14 | redistribution_stage2_v4_cae_coef_14 | 0.117641 | 0.001276 |
| RL | redistribution_stage2_v4_cae | eta | 15 | redistribution_stage2_v4_cae_coef_15 | 0.060649 | 0.002411 |
| RL | redistribution_stage2_v4_cae | eta | 16 | redistribution_stage2_v4_cae_coef_16 | 0.075641 | 0.001652 |
| RL | q_no_td_modify | beta | 0 | intercept | 0.099941 | 0.126046 |
| RL | q_no_td_modify | beta | 1 | weekday_vs_weekend | -0.049682 | 0.066115 |
| RL | q_no_td_modify | beta | 2 | slot_pm | -0.003834 | 0.003081 |
| RL | q_no_td_modify | beta | 3 | E_w | 0.008567 | 0.037982 |
| RL | q_no_td_modify | beta | 4 | b_hat | 1.164768 | 0.066578 |
| RL | q_no_td_modify | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify | beta | 6 | M_Y_anticipated_affect_ewma | 0.259052 | 0.010790 |
| RL | q_no_td_modify | beta | 7 | M_Y_fourSC_ewma | -0.023309 | 0.002881 |
| RL | q_no_td_modify | beta | 8 | M_E_pageview_ewma | 0.006611 | 0.000831 |
| RL | q_no_td_modify | beta | 9 | M_E_fitbit_wear_ewma | -0.111742 | 0.006269 |
| RL | q_no_td_modify | beta | 10 | M_E_survey_complete_ewma | -0.026429 | 0.008025 |
| RL | q_no_td_modify | beta | 11 | yesterday_step_count | -0.030799 | 0.003099 |
| RL | q_no_td_modify | beta | 12 | prior2hour_step_count | -0.012301 | 0.000917 |
| RL | q_no_td_modify | beta | 13 | walk_interaction_7d | -0.084698 | 0.017976 |
| RL | q_no_td_modify | beta | 14 | A | 0.012344 | 0.002621 |
| RL | q_no_td_modify | beta | 15 | A*E_w | -0.007062 | 0.002650 |
| RL | q_no_td_modify | beta | 16 | A*b_hat | 0.009352 | 0.000967 |
| RL | q_no_td_modify | beta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify | beta | 18 | A*yesterday_step_count | 0.000556 | 0.002110 |
| RL | q_no_td_modify | beta | 19 | A*prior2hour_step_count | 0.004161 | 0.000530 |
| RL | q_no_td_modify | beta | 20 | A*walk_interaction_7d | -0.005697 | 0.001322 |
| RL | q_no_td_modify | beta | 21 | A*weekday_vs_weekend | 0.009547 | 0.005985 |
| RL | q_no_td_modify | beta | 22 | A*slot_pm | 0.000416 | 0.001902 |
| RL | q_no_td_modify_g09 | beta | 0 | intercept | 0.141270 | 0.213146 |
| RL | q_no_td_modify_g09 | beta | 1 | weekday_vs_weekend | -0.052351 | 0.208633 |
| RL | q_no_td_modify_g09 | beta | 2 | slot_pm | -0.003210 | 0.009406 |
| RL | q_no_td_modify_g09 | beta | 3 | E_w | 0.012719 | 0.073038 |
| RL | q_no_td_modify_g09 | beta | 4 | b_hat | 1.567322 | 0.104417 |
| RL | q_no_td_modify_g09 | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify_g09 | beta | 6 | M_Y_anticipated_affect_ewma | 0.439991 | 0.026550 |
| RL | q_no_td_modify_g09 | beta | 7 | M_Y_fourSC_ewma | -0.029057 | 0.005125 |
| RL | q_no_td_modify_g09 | beta | 8 | M_E_pageview_ewma | 0.012938 | 0.001716 |
| RL | q_no_td_modify_g09 | beta | 9 | M_E_fitbit_wear_ewma | -0.189261 | 0.012562 |
| RL | q_no_td_modify_g09 | beta | 10 | M_E_survey_complete_ewma | -0.039895 | 0.018475 |
| RL | q_no_td_modify_g09 | beta | 11 | yesterday_step_count | -0.039804 | 0.005858 |
| RL | q_no_td_modify_g09 | beta | 12 | prior2hour_step_count | -0.017199 | 0.001796 |
| RL | q_no_td_modify_g09 | beta | 13 | walk_interaction_7d | -0.115849 | 0.031134 |
| RL | q_no_td_modify_g09 | beta | 14 | A | 0.016776 | 0.004367 |
| RL | q_no_td_modify_g09 | beta | 15 | A*E_w | -0.010823 | 0.005040 |
| RL | q_no_td_modify_g09 | beta | 16 | A*b_hat | 0.016060 | 0.001967 |
| RL | q_no_td_modify_g09 | beta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_no_td_modify_g09 | beta | 18 | A*yesterday_step_count | 0.000652 | 0.003855 |
| RL | q_no_td_modify_g09 | beta | 19 | A*prior2hour_step_count | 0.006081 | 0.000966 |
| RL | q_no_td_modify_g09 | beta | 20 | A*walk_interaction_7d | -0.006145 | 0.002926 |
| RL | q_no_td_modify_g09 | beta | 21 | A*weekday_vs_weekend | 0.011895 | 0.012510 |
| RL | q_no_td_modify_g09 | beta | 22 | A*slot_pm | 0.002092 | 0.003562 |
| RL | q_redistribution_v4 | beta | 0 | intercept | 0.439137 | 0.369212 |
| RL | q_redistribution_v4 | beta | 1 | weekday_vs_weekend | -0.035347 | 0.022177 |
| RL | q_redistribution_v4 | beta | 2 | slot_pm | 0.004664 | 0.000857 |
| RL | q_redistribution_v4 | beta | 3 | E_w | -0.551972 | 0.161150 |
| RL | q_redistribution_v4 | beta | 4 | b_hat | 1.737389 | 0.159874 |
| RL | q_redistribution_v4 | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4 | beta | 6 | M_Y_anticipated_affect_ewma | 0.260920 | 0.016828 |
| RL | q_redistribution_v4 | beta | 7 | M_Y_fourSC_ewma | -0.025548 | 0.017339 |
| RL | q_redistribution_v4 | beta | 8 | M_E_pageview_ewma | 0.020107 | 0.009507 |
| RL | q_redistribution_v4 | beta | 9 | M_E_fitbit_wear_ewma | -0.059604 | 0.031808 |
| RL | q_redistribution_v4 | beta | 10 | M_E_survey_complete_ewma | 0.068910 | 0.027783 |
| RL | q_redistribution_v4 | beta | 11 | yesterday_step_count | -0.036813 | 0.032775 |
| RL | q_redistribution_v4 | beta | 12 | prior2hour_step_count | -0.016873 | 0.005679 |
| RL | q_redistribution_v4 | beta | 13 | walk_interaction_7d | -0.096317 | 0.041126 |
| RL | q_redistribution_v4 | beta | 14 | A | 0.019979 | 0.008725 |
| RL | q_redistribution_v4 | beta | 15 | A*E_w | -0.014842 | 0.008004 |
| RL | q_redistribution_v4 | beta | 16 | A*b_hat | 0.008613 | 0.002930 |
| RL | q_redistribution_v4 | beta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4 | beta | 18 | A*yesterday_step_count | 0.003134 | 0.002851 |
| RL | q_redistribution_v4 | beta | 19 | A*prior2hour_step_count | 0.001478 | 0.001500 |
| RL | q_redistribution_v4 | beta | 20 | A*walk_interaction_7d | 0.007975 | 0.003570 |
| RL | q_redistribution_v4 | beta | 21 | A*weekday_vs_weekend | 0.018883 | 0.004951 |
| RL | q_redistribution_v4 | beta | 22 | A*slot_pm | 0.003999 | 0.001693 |
| RL | q_redistribution_v4_cae | beta | 0 | intercept | 0.119930 | 0.281815 |
| RL | q_redistribution_v4_cae | beta | 1 | weekday_vs_weekend | -0.064976 | 0.020712 |
| RL | q_redistribution_v4_cae | beta | 2 | slot_pm | -0.004523 | 0.000614 |
| RL | q_redistribution_v4_cae | beta | 3 | E_w | 0.021035 | 0.098402 |
| RL | q_redistribution_v4_cae | beta | 4 | b_hat | 1.631481 | 0.143039 |
| RL | q_redistribution_v4_cae | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae | beta | 6 | M_Y_anticipated_affect_ewma | 0.233137 | 0.012473 |
| RL | q_redistribution_v4_cae | beta | 7 | M_Y_fourSC_ewma | -0.021946 | 0.008817 |
| RL | q_redistribution_v4_cae | beta | 8 | M_E_pageview_ewma | 0.012140 | 0.004425 |
| RL | q_redistribution_v4_cae | beta | 9 | M_E_fitbit_wear_ewma | -0.099398 | 0.019210 |
| RL | q_redistribution_v4_cae | beta | 10 | M_E_survey_complete_ewma | 0.039921 | 0.011406 |
| RL | q_redistribution_v4_cae | beta | 11 | yesterday_step_count | -0.034487 | 0.012555 |
| RL | q_redistribution_v4_cae | beta | 12 | prior2hour_step_count | -0.013421 | 0.002929 |
| RL | q_redistribution_v4_cae | beta | 13 | walk_interaction_7d | -0.112644 | 0.037472 |
| RL | q_redistribution_v4_cae | beta | 14 | A | 0.008439 | 0.004733 |
| RL | q_redistribution_v4_cae | beta | 15 | A*E_w | -0.006058 | 0.002788 |
| RL | q_redistribution_v4_cae | beta | 16 | A*b_hat | 0.012533 | 0.001881 |
| RL | q_redistribution_v4_cae | beta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae | beta | 18 | A*yesterday_step_count | 0.003495 | 0.002482 |
| RL | q_redistribution_v4_cae | beta | 19 | A*prior2hour_step_count | 0.002018 | 0.000586 |
| RL | q_redistribution_v4_cae | beta | 20 | A*walk_interaction_7d | 0.008102 | 0.001867 |
| RL | q_redistribution_v4_cae | beta | 21 | A*weekday_vs_weekend | 0.013382 | 0.003053 |
| RL | q_redistribution_v4_cae | beta | 22 | A*slot_pm | 0.000111 | 0.001915 |
| RL | q_redistribution_v4_cae_g0 | beta | 0 | intercept | 0.047711 | 0.067949 |
| RL | q_redistribution_v4_cae_g0 | beta | 1 | weekday_vs_weekend | -0.055538 | 0.271446 |
| RL | q_redistribution_v4_cae_g0 | beta | 2 | slot_pm | -0.004522 | 0.005102 |
| RL | q_redistribution_v4_cae_g0 | beta | 3 | E_w | 0.015878 | 0.038365 |
| RL | q_redistribution_v4_cae_g0 | beta | 4 | b_hat | 0.843132 | 0.043994 |
| RL | q_redistribution_v4_cae_g0 | beta | 5 | b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae_g0 | beta | 6 | M_Y_anticipated_affect_ewma | -0.083356 | 0.018881 |
| RL | q_redistribution_v4_cae_g0 | beta | 7 | M_Y_fourSC_ewma | -0.010644 | 0.009898 |
| RL | q_redistribution_v4_cae_g0 | beta | 8 | M_E_pageview_ewma | 0.002194 | 0.005614 |
| RL | q_redistribution_v4_cae_g0 | beta | 9 | M_E_fitbit_wear_ewma | 0.036701 | 0.020077 |
| RL | q_redistribution_v4_cae_g0 | beta | 10 | M_E_survey_complete_ewma | 0.063152 | 0.026577 |
| RL | q_redistribution_v4_cae_g0 | beta | 11 | yesterday_step_count | -0.021206 | 0.011935 |
| RL | q_redistribution_v4_cae_g0 | beta | 12 | prior2hour_step_count | -0.005397 | 0.002894 |
| RL | q_redistribution_v4_cae_g0 | beta | 13 | walk_interaction_7d | -0.043313 | 0.023958 |
| RL | q_redistribution_v4_cae_g0 | beta | 14 | A | 0.000216 | 0.003396 |
| RL | q_redistribution_v4_cae_g0 | beta | 15 | A*E_w | 0.000334 | 0.005485 |
| RL | q_redistribution_v4_cae_g0 | beta | 16 | A*b_hat | 0.001099 | 0.004460 |
| RL | q_redistribution_v4_cae_g0 | beta | 17 | A*b_tilde | 0.000000 | 1.000000 |
| RL | q_redistribution_v4_cae_g0 | beta | 18 | A*yesterday_step_count | 0.003271 | 0.004739 |
| RL | q_redistribution_v4_cae_g0 | beta | 19 | A*prior2hour_step_count | -0.001419 | 0.001709 |
| RL | q_redistribution_v4_cae_g0 | beta | 20 | A*walk_interaction_7d | 0.009254 | 0.005451 |
| RL | q_redistribution_v4_cae_g0 | beta | 21 | A*weekday_vs_weekend | 0.007956 | 0.006740 |
| RL | q_redistribution_v4_cae_g0 | beta | 22 | A*slot_pm | -0.001881 | 0.005664 |

## Joint Modified-TD Priors

| prior_family | model | block | index | feature | prior_mean | prior_variance |
| --- | --- | --- | --- | --- | --- | --- |
| Joint Modified TD | q_td_modify_joint | eta | 0 | eta_intercept | 0.674494 | 0.158648 |
| Joint Modified TD | q_td_modify_joint | eta | 1 | eta_E_w | -0.109163 | 0.090594 |
| Joint Modified TD | q_td_modify_joint | eta | 2 | eta_b_hat | -0.355550 | 0.096576 |
| Joint Modified TD | q_td_modify_joint | eta | 3 | eta_b_tilde | 0.000000 | 1.000000 |
| Joint Modified TD | q_td_modify_joint | beta | 4 | beta_intercept | 0.574046 | 0.158448 |
| Joint Modified TD | q_td_modify_joint | beta | 5 | beta_weekday_vs_weekend | -0.092121 | 0.176855 |
| Joint Modified TD | q_td_modify_joint | beta | 6 | beta_slot_pm | 0.097715 | 0.004605 |
| Joint Modified TD | q_td_modify_joint | beta | 7 | beta_E_w | -0.066121 | 0.063407 |
| Joint Modified TD | q_td_modify_joint | beta | 8 | beta_b_hat | 0.068394 | 0.080765 |
| Joint Modified TD | q_td_modify_joint | beta | 9 | beta_b_tilde | 0.000000 | 1.000000 |
| Joint Modified TD | q_td_modify_joint | beta | 10 | beta_M_Y_anticipated_affect_ewma | 0.710130 | 0.030515 |
| Joint Modified TD | q_td_modify_joint | beta | 11 | beta_M_Y_fourSC_ewma | -0.025666 | 0.006040 |
| Joint Modified TD | q_td_modify_joint | beta | 12 | beta_M_E_pageview_ewma | 0.016181 | 0.002167 |
| Joint Modified TD | q_td_modify_joint | beta | 13 | beta_M_E_fitbit_wear_ewma | -0.324604 | 0.010355 |
| Joint Modified TD | q_td_modify_joint | beta | 14 | beta_M_E_survey_complete_ewma | -0.061443 | 0.014664 |
| Joint Modified TD | q_td_modify_joint | beta | 15 | beta_yesterday_step_count | -0.005066 | 0.004206 |
| Joint Modified TD | q_td_modify_joint | beta | 16 | beta_prior2hour_step_count | -0.009902 | 0.001551 |
| Joint Modified TD | q_td_modify_joint | beta | 17 | beta_walk_interaction_7d | -0.007241 | 0.011462 |
| Joint Modified TD | q_td_modify_joint | beta | 18 | beta_A | 0.025912 | 0.003064 |
| Joint Modified TD | q_td_modify_joint | beta | 19 | beta_A*E_w | -0.011626 | 0.003323 |
| Joint Modified TD | q_td_modify_joint | beta | 20 | beta_A*b_hat | -0.057843 | 0.001968 |
| Joint Modified TD | q_td_modify_joint | beta | 21 | beta_A*b_tilde | 0.000000 | 1.000000 |
| Joint Modified TD | q_td_modify_joint | beta | 22 | beta_A*yesterday_step_count | 0.000901 | 0.002260 |
| Joint Modified TD | q_td_modify_joint | beta | 23 | beta_A*prior2hour_step_count | 0.002237 | 0.000884 |
| Joint Modified TD | q_td_modify_joint | beta | 24 | beta_A*walk_interaction_7d | 0.008062 | 0.002493 |
| Joint Modified TD | q_td_modify_joint | beta | 25 | beta_A*weekday_vs_weekend | -0.004488 | 0.010302 |
| Joint Modified TD | q_td_modify_joint | beta | 26 | beta_A*slot_pm | -0.014411 | 0.002766 |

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
| 0.103455 |  |  |  | False | False | q_no_td_modify | fqi_target | 0 | intercept | False | 0.000000 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.049396 | 0.027307 | -1.808897 | 0.070467 | False | False | q_no_td_modify | fqi_target | 1 | weekday_vs_weekend | True | 0.372678 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.003354 | 0.010477 | -0.320165 | 0.748843 | False | False | q_no_td_modify | fqi_target | 2 | slot_pm | True | 0.500000 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| 0.007249 | 0.004154 | 1.745059 | 0.080975 | False | False | q_no_td_modify | fqi_target | 3 | E_w | True | 0.601122 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| 1.171804 | 0.004306 | 272.152369 | 0.000000 | True | True | q_no_td_modify | fqi_target | 4 | b_hat | True | 0.927266 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| 2.334239e-16 |  |  |  | False | False | q_no_td_modify | fqi_target | 5 | b_tilde | False | 0.000000 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| 0.256603 | 0.010120 | 25.354940 | 7.926955e-142 | True | True | q_no_td_modify | fqi_target | 6 | M_Y_anticipated_affect_ewma | True | 0.357107 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.024334 | 0.003433 | -7.088963 | 1.351206e-12 | True | True | q_no_td_modify | fqi_target | 7 | M_Y_fourSC_ewma | True | 0.937721 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| 0.006329 | 0.002120 | 2.985099 | 0.002835 | True | True | q_no_td_modify | fqi_target | 8 | M_E_pageview_ewma | True | 0.661644 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.110522 | 0.005952 | -18.567918 | 5.842539e-77 | True | True | q_no_td_modify | fqi_target | 9 | M_E_fitbit_wear_ewma | True | 0.444043 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.027347 | 0.005038 | -5.428634 | 5.678703e-08 | True | True | q_no_td_modify | fqi_target | 10 | M_E_survey_complete_ewma | True | 0.403344 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.029981 | 0.001801 | -16.646648 | 3.200350e-62 | True | True | q_no_td_modify | fqi_target | 11 | yesterday_step_count | True | 1.067725 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.015950 | 0.005228 | -3.050928 | 0.002281 | True | True | q_no_td_modify | fqi_target | 12 | prior2hour_step_count | True | 0.911471 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.087982 | 0.008224 | -10.698791 | 1.031152e-26 | True | True | q_no_td_modify | fqi_target | 13 | walk_interaction_7d | True | 0.341588 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| 0.011521 | 0.016071 | 0.716881 | 0.473448 | False | False | q_no_td_modify | fqi_target | 14 | A | True | 0.499919 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.006538 | 0.008385 | -0.779678 | 0.435580 | False | False | q_no_td_modify | fqi_target | 15 | A*E_w | True | 0.755734 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| 0.008791 | 0.007248 | 1.212881 | 0.225175 | False | False | q_no_td_modify | fqi_target | 16 | A*b_hat | True | 0.648567 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -3.655110e-17 |  |  |  | False | False | q_no_td_modify | fqi_target | 17 | A*b_tilde | False | 0.000000 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| 0.001788 | 0.002264 | 0.789879 | 0.429598 | False | False | q_no_td_modify | fqi_target | 18 | A*yesterday_step_count | True | 0.783006 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| 0.003901 | 0.003802 | 1.026045 | 0.304871 | False | False | q_no_td_modify | fqi_target | 19 | A*prior2hour_step_count | True | 0.646943 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.004449 | 0.015386 | -0.289135 | 0.772478 | False | False | q_no_td_modify | fqi_target | 20 | A*walk_interaction_7d | True | 0.319545 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| 0.009893 | 0.027902 | 0.354570 | 0.722912 | False | False | q_no_td_modify | fqi_target | 21 | A*weekday_vs_weekend | True | 0.281550 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
| -0.001481 | 0.010159 | -0.145800 | 0.884079 | False | False | q_no_td_modify | fqi_target | 22 | A*slot_pm | True | 0.428683 | 4896 | 42 | 23 | exchangeable | 25 | 1.000000 | 0.029038 | beta |
