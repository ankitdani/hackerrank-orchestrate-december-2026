# Evaluation

Evaluated 2026-12-13: 500 requests. **500 PASS, 0 REVIEW, 0 FAIL.** A model also reviewed the written advice of 0 requests.

## What the verdicts mean

- **PASS**: every code check passed, and the model review, where it ran, found nothing wrong.
- **REVIEW**: the figures and the decision passed, but the model review objects to something in the text.
- **FAIL**: a code check found a problem.

## What is checked

| Step | Checked by | Question |
| --- | --- | --- |
| evidence | code | Did the agent retrieve the right brief and every visible delivery, and cite only records that exist, belong to the request and predate its cutoff? |
| metrics | code | Do the reported figures, statuses and limit checks match a separate calculation from the database? |
| comparisons | code | Are all finished tests reported with the right arms and totals, and do test prices fit? |
| decision | code | Are eligibility, caps, the budget and the secondary limit respected, and could no dollar move to a better ad that passes? |
| model review | gpt-6-luna | **evidence**: every factual claim in the rationale, findings and evidence notes agrees with the records; **comparison**: a finished test is credited only with what it isolated, problems in its assignment are respected, and a proposed test changes one thing, answers the client's question and respects cost and dates; **creative**: what is said about a picture, video or caption matches the ads, and no edit breaks a placement rule or invents an offer or claim; **answer**: the plan answers what the request asks, with the real reason the funded ads won |

The code checks use their own SQL and import nothing from the agent's tools, rules, solver or writer.

## Limits of this evaluation

- The model review uses the same model as the advice writer, so it can share its blind spots. The code checks carry more weight.
- Whether a creative meets a placement rule is taken from the agent's own ruling. The code checks only that the decision follows from it.
- For the two requests with named booking options, code checks the quoted amounts but not which option is best. Those two are solved by hand in `tests/`.

## Verdicts

| Case | Verdict | Reason | Steps |
| --- | --- | --- | --- |
| case_36 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $125 (primary $4,819.36, secondary 3.61%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_37 | PASS | Recomputed and confirmed: ad_98 in Colorado $65 (primary $6.79, secondary 7.91%); ad_98 in Texas $35 (primary $20.19, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_38 | PASS | Recomputed and confirmed: ad_67 in Greater London $145 (primary $2.62, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_41 | PASS | Recomputed and confirmed: ad_147 in Greater London $135 (primary $3.80, secondary 6.86%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_43 | PASS | Recomputed and confirmed: ad_41 in California $160 (primary $4.15, secondary 7.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_44 | PASS | Recomputed and confirmed: ad_50 in Northeast $125 (primary $3,624.90, secondary 4.29%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_46 | PASS | Recomputed and confirmed: ad_58 in US Eastern $135 (primary $4.14, secondary 10.42%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_47 | PASS | Recomputed and confirmed: ad_162 in US Eastern $135 (primary $4.36, secondary 10.75%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_48 | PASS | Recomputed and confirmed: ad_160 in Northeast $130 (primary $3.42, secondary 19.20%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_49 | PASS | Recomputed and confirmed: ad_72 in Parbhani $150 (primary $5.98, secondary 7.59%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_50 | PASS | Recomputed and confirmed: ad_01 in New York City $47 (primary $4.33, secondary 8.33%); ad_05 in Chicago $68 (primary $6.07, secondary 8.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_52 | PASS | Recomputed and confirmed: ad_71 in Nashik $150 (primary $7.34, secondary 9.17%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_54 | PASS | Recomputed and confirmed: ad_41 in California $150 (primary 108, secondary 7.63%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_55 | PASS | Recomputed and confirmed: ad_47 in Northeast $60 (primary $5.28, secondary 5.31%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_57 | PASS | Recomputed and confirmed: ad_28 in Dallas–Fort Worth $145 (primary $5.10, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_58 | PASS | Recomputed and confirmed: ad_131 in Texas $120 (primary $11.20, secondary 8.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_59 | PASS | Recomputed and confirmed: ad_101 in Los Angeles $135 (primary $359.80, secondary 6.19%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_60 | PASS | Recomputed and confirmed: ad_71 in Nashik $150 (primary $9.34, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_61 | PASS | Recomputed and confirmed: ad_64 in designated area A $140 (primary $8.14, secondary 2.27%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_62 | PASS | Recomputed and confirmed: ad_136 in West Coast $62 (primary $5.59, secondary 10.34%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_63 | PASS | Recomputed and confirmed: ad_28 in Dallas–Fort Worth $131 (primary 48, secondary 7.69%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_64 | PASS | Recomputed and confirmed: ad_132 in Texas $120 (primary $8.17, secondary 6.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_65 | PASS | Recomputed and confirmed: ad_58 in US Eastern $135 (primary $4.36, secondary 9.38%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_67 | PASS | Recomputed and confirmed: ad_124 in New York $155 (primary $3,745.92, secondary 6.32%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_68 | PASS | Recomputed and confirmed: ad_92 in California $125 (primary $4.54, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_70 | PASS | Recomputed and confirmed: ad_92 in California $125 (primary $4.18, secondary 7.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_71 | PASS | Recomputed and confirmed: ad_200 in California $150 (primary $13.45, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_72 | PASS | Recomputed and confirmed: ad_85 in Hyderabad $120 (primary $5.23, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_73 | PASS | Recomputed and confirmed: ad_135 in Northeast $125 (primary $4.91, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_74 | PASS | Recomputed and confirmed: ad_127 in Northeast $160 (primary $3.53, secondary 7.27%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_75 | PASS | Funding nothing is right: ad_54 in Northeast: its creative does not meet the placement rule; ad_55 in Northeast: its creative does not meet the placement rule. | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_76 | PASS | Recomputed and confirmed: ad_23 in Greater London $135 (primary $6.43, secondary 88.18%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_77 | PASS | Recomputed and confirmed: ad_158 in Northeast $120 (primary $4.45, secondary 7.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_78 | PASS | Recomputed and confirmed: ad_219 in California $125 (primary $5.57, secondary 7.02%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_80 | PASS | Recomputed and confirmed: ad_178 in US Eastern $140 (primary $4.40, secondary 0.95%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_81 | PASS | Recomputed and confirmed: ad_123 in New York $155 (primary $785.86, secondary 5.56%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_82 | PASS | Recomputed and confirmed: ad_135 in Northeast $72 (primary $5.09, secondary 9.09%); ad_136 in West Coast $38 (primary $8.15, secondary 10.47%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_83 | PASS | Recomputed and confirmed: ad_76 in Greater London $77 (primary $11.59, secondary 15.93%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_85 | PASS | Recomputed and confirmed: ad_97 in Colorado $130 (primary $5.68, secondary 9.47%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_86 | PASS | Recomputed and confirmed: ad_208 in Northeast $160 (primary $7.84, secondary 6.52%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_87 | PASS | Recomputed and confirmed: ad_12 in Seattle $65 (primary $5.99, secondary 7.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_88 | PASS | Recomputed and confirmed: ad_01 in New York City $81 (primary $4.33, secondary 8.33%); ad_05 in Chicago $68 (primary $6.07, secondary 8.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_89 | PASS | Recomputed and confirmed: ad_33 in Mumbai $150 (primary $8.17, secondary 8.74%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_90 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $125 (primary 38, secondary 3.28%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_91 | PASS | Recomputed and confirmed: ad_58 in US Eastern $83 (primary $4.19, secondary 9.43%); ad_61 in US Pacific $64 (primary $5.45, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_93 | PASS | Recomputed and confirmed: ad_214 in California $155 (primary $9.51, secondary 4.76%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_94 | PASS | Recomputed and confirmed: ad_71 in Nashik $150 (primary $7.04, secondary 7.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_99 | PASS | Recomputed and confirmed: ad_67 in Greater London $145 (primary $5.58, secondary 4.44%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_100 | PASS | Recomputed and confirmed: ad_127 in Northeast $95 (primary $4.73, secondary 7.98%); ad_128 in Midwest $65 (primary $7.27, secondary 7.62%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_101 | PASS | Recomputed and confirmed: ad_102 in Los Angeles $135 (primary $4.40, secondary 5.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_102 | PASS | Recomputed and confirmed: ad_13 in Seattle $130 (primary $3.36, secondary 7.38%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_103 | PASS | Recomputed and confirmed: ad_55 in Northeast $108 (primary $13.15, secondary 16.98%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_106 | PASS | Recomputed and confirmed: ad_117 in California $150 (primary $5.15, secondary 8.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_107 | PASS | Recomputed and confirmed: ad_156 in California $160 (primary $3.47, secondary 8.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_109 | PASS | Recomputed and confirmed: ad_61 in US Eastern $67 (primary $7.33, secondary 10.11%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_111 | PASS | Recomputed and confirmed: ad_140 in Northeast $130 (primary $5.50, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_112 | PASS | Recomputed and confirmed: ad_172 in Hyderabad $120 (primary $3.85, secondary 8.85%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_113 | PASS | Recomputed and confirmed: ad_58 in US Eastern $45 (primary $4.19, secondary 9.43%); ad_61 in US Pacific $64 (primary $5.45, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_114 | PASS | Recomputed and confirmed: ad_81 in Atlanta $160 (primary $5.43, secondary 7.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_115 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $125 (primary 128, secondary 1.96%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_116 | PASS | Recomputed and confirmed: ad_72 in Parbhani $150 (primary $6.52, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_117 | PASS | Recomputed and confirmed: ad_21 in Greater London $135 (primary $4.10, secondary 4.92%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_118 | PASS | Recomputed and confirmed: ad_38 in California $77 (primary $10.39, secondary 5.49%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_119 | PASS | Recomputed and confirmed: ad_55 in Northeast $65 (primary $10.63, secondary 18.06%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_121 | PASS | Recomputed and confirmed: ad_92 in California $52 (primary $3.54, secondary 7.55%); ad_93 in New York $70 (primary $4.84, secondary 8.16%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_122 | PASS | Recomputed and confirmed: ad_102 in Los Angeles $68 (primary $5.05, secondary 4.17%); ad_101 in Orange County $71 (primary $7.07, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_123 | PASS | Recomputed and confirmed: ad_176 in Los Angeles $135 (primary $3.74, secondary 7.50%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_124 | PASS | Recomputed and confirmed: ad_114 in Northeast $72 (primary $9.10, secondary 7.48%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_126 | PASS | Recomputed and confirmed: ad_199 in Northeast $145 (primary $15.13, secondary 6.45%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_127 | PASS | Recomputed and confirmed: ad_196 in Dallas–Fort Worth $145 (primary $31.57, secondary 7.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_128 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $125 (primary 91, secondary 5.49%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_129 | PASS | Recomputed and confirmed: ad_25 in United States $70 (primary $9.84, secondary 5.83%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_131 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $125 (primary 200, secondary 2.70%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_132 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $125 (primary 170, secondary 4.17%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_133 | PASS | Recomputed and confirmed: ad_54 in Northeast $130 (primary $4.60, secondary 18.42%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_134 | PASS | Recomputed and confirmed: ad_148 in Greater London $135 (primary $3.37, secondary 6.54%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_135 | PASS | Recomputed and confirmed: ad_61 in US Eastern $135 (primary $5.72, secondary 9.30%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_138 | PASS | Recomputed and confirmed: ad_21 in Greater London $58 (primary $4.67, secondary 5.88%); ad_23 in West Midlands $77 (primary $6.22, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_139 | PASS | Recomputed and confirmed: ad_42 in California $80 (primary $6.62, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_140 | PASS | Recomputed and confirmed: ad_113 in Northeast $145 (primary $4.52, secondary 7.32%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_141 | PASS | Recomputed and confirmed: ad_101 in Los Angeles $135 (primary $5.62, secondary 6.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_142 | PASS | Recomputed and confirmed: ad_127 in Northeast $160 (primary $4.74, secondary 8.11%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_143 | PASS | Recomputed and confirmed: ad_113 in Northeast $82 (primary $6.08, secondary 7.69%); ad_114 in West Coast $63 (primary $9.40, secondary 7.45%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_145 | PASS | Recomputed and confirmed: ad_92 in California $125 (primary $4,265.13, secondary 7.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_147 | PASS | Recomputed and confirmed: ad_55 in Northeast $130 (primary $5.49, secondary 18.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_148 | PASS | Recomputed and confirmed: ad_47 in West Coast $60 (primary $8.28, secondary 5.73%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_149 | PASS | Recomputed and confirmed: ad_131 in Texas $120 (primary $5.82, secondary 7.28%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_150 | PASS | Recomputed and confirmed: ad_50 in Northeast $62 (primary $4,194.80, secondary 5.88%); ad_51 in Midwest $35 (primary $2,286.00, secondary 5.43%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_151 | PASS | Recomputed and confirmed: ad_124 in New York $155 (primary $2,692.76, secondary 6.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_152 | PASS | Recomputed and confirmed: ad_33 in Mumbai $150 (primary $3.29, secondary 6.06%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_153 | PASS | Recomputed and confirmed: ad_54 in Northeast $80 (primary $4.08, secondary 17.31%); ad_55 in West Coast $73 (primary $5.10, secondary 18.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_155 | PASS | Recomputed and confirmed: ad_123 in New York $155 (primary $5,863.12, secondary 5.74%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_156 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $62 (primary 187, secondary 2.41%); ad_11 in Chicago $35 (primary 88, secondary 3.45%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_157 | PASS | Recomputed and confirmed: ad_98 in Colorado $130 (primary $4.50, secondary 7.02%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_158 | PASS | Recomputed and confirmed: ad_123 in New York $155 (primary $3,843.07, secondary 5.13%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_160 | PASS | Recomputed and confirmed: ad_21 in Greater London $135 (primary $8.11, secondary 4.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_161 | PASS | Recomputed and confirmed: ad_92 in California $125 (primary $9.83, secondary 9.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_162 | PASS | Recomputed and confirmed: ad_75 in Greater London $155 (primary $6.33, secondary 14.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_164 | PASS | Recomputed and confirmed: ad_01 in New York City $120 (primary $4.86, secondary 9.30%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_165 | PASS | Recomputed and confirmed: ad_135 in Northeast $72 (primary $4.56, secondary 9.09%); ad_136 in West Coast $53 (primary $7.30, secondary 10.47%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_166 | PASS | Recomputed and confirmed: ad_179 in Northeast $145 (primary $4.67, secondary 8.54%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_168 | PASS | Recomputed and confirmed: ad_29 in Dallas–Fort Worth $72 (primary $9.32, secondary 7.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_169 | PASS | Recomputed and confirmed: ad_47 in Northeast $120 (primary $3.68, secondary 6.29%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_170 | PASS | Recomputed and confirmed: ad_107 in US Eastern $140 (primary $4.75, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_171 | PASS | Recomputed and confirmed: ad_68 in Greater London $145 (primary $4.60, secondary 6.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_172 | PASS | Recomputed and confirmed: ad_76 in Greater London $77 (primary $12.11, secondary 15.93%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_173 | PASS | Recomputed and confirmed: ad_68 in Greater London $145 (primary $4.43, secondary 5.38%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_175 | PASS | Recomputed and confirmed: ad_140 in Northeast $130 (primary $3.32, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_176 | PASS | Recomputed and confirmed: ad_41 in California $160 (primary $6.18, secondary 7.69%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_177 | PASS | Recomputed and confirmed: ad_50 in Northeast $125 (primary $452.32, secondary 6.06%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_178 | PASS | Recomputed and confirmed: ad_46 in Northeast $120 (primary $4.71, secondary 4.76%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_179 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $125 (primary 198, secondary 6.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_180 | PASS | Recomputed and confirmed: ad_50 in Northeast $125 (primary $4,385.92, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_182 | PASS | Recomputed and confirmed: ad_54 in Northeast $60 (primary $4.08, secondary 17.31%); ad_55 in West Coast $73 (primary $5.10, secondary 18.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_183 | PASS | Recomputed and confirmed: ad_50 in Northeast $125 (primary $2,825.58, secondary 3.57%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_184 | PASS | Recomputed and confirmed: ad_169 in Greater London $155 (primary $4.71, secondary 17.36%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_188 | PASS | Recomputed and confirmed: ad_34 in Mumbai $118 (primary $4.21, secondary 7.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_189 | PASS | Recomputed and confirmed: ad_139 in Northeast $130 (primary $6.66, secondary 83.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_190 | PASS | Recomputed and confirmed: ad_102 in Los Angeles $135 (primary $4.33, secondary 4.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_191 | PASS | Recomputed and confirmed: ad_118 in Florida $75 (primary $5.89, secondary 4.76%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_192 | PASS | Recomputed and confirmed: ad_201 in California $150 (primary $9.94, secondary 6.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_193 | PASS | Recomputed and confirmed: ad_102 in Los Angeles $135 (primary $3.92, secondary 4.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_195 | PASS | Recomputed and confirmed: ad_127 in Northeast $60 (primary $4.98, secondary 7.98%); ad_128 in Midwest $90 (primary $7.66, secondary 7.62%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_196 | PASS | Recomputed and confirmed: ad_170 in Atlanta $160 (primary $5.10, secondary 9.09%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_197 | PASS | Recomputed and confirmed: ad_76 in Greater London $142 (primary 100, secondary 15.31%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_198 | PASS | Recomputed and confirmed: ad_81 in Atlanta $160 (primary $3.99, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_199 | PASS | Recomputed and confirmed: ad_51 in Northeast $125 (primary $4,290.50, secondary 5.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_200 | PASS | Recomputed and confirmed: ad_81 in Atlanta $160 (primary $10.13, secondary 8.85%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_201 | PASS | Recomputed and confirmed: ad_41 in California $80 (primary $5.55, secondary 7.06%); ad_42 in Texas $35 (primary $16.50, secondary 7.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_202 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $125 (primary 105, secondary 3.85%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_205 | PASS | Recomputed and confirmed: ad_63 in designated area A $85 (primary $3.13, secondary 2.80%); ad_64 in designated area B $55 (primary $4.35, secondary 2.65%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_207 | PASS | Recomputed and confirmed: ad_131 in Texas $70 (primary $5.82, secondary 8.33%); ad_132 in New York $35 (primary $8.15, secondary 6.94%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_208 | PASS | Recomputed and confirmed: ad_28 in Dallas–Fort Worth $145 (primary $5.58, secondary 5.71%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_209 | PASS | Recomputed and confirmed: ad_55 in Northeast $130 (primary $3.73, secondary 82.50%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_210 | PASS | Recomputed and confirmed: ad_136 in Northeast $62 (primary $12.69, secondary 10.47%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_211 | PASS | Recomputed and confirmed: ad_51 in Northeast $125 (primary $7,893.62, secondary 4.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_212 | PASS | Recomputed and confirmed: ad_123 in New York $77 (primary $6,158.24, secondary 6.25%); ad_124 in Massachusetts $35 (primary $1,923.13, secondary 4.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_213 | PASS | Recomputed and confirmed: ad_58 in US Eastern $135 (primary $3.67, secondary 9.71%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_214 | PASS | Recomputed and confirmed: ad_86 in Hyderabad $120 (primary $4.16, secondary 7.73%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_215 | PASS | Recomputed and confirmed: ad_82 in Atlanta $160 (primary $4.17, secondary 7.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_216 | PASS | Recomputed and confirmed: ad_195 in California $160 (primary $8.34, secondary 6.56%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_217 | PASS | Recomputed and confirmed: ad_131 in Texas $120 (primary $7.18, secondary 8.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_218 | PASS | Recomputed and confirmed: ad_81 in Atlanta $160 (primary $5.08, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_219 | PASS | Recomputed and confirmed: ad_13 in Seattle $130 (primary $8.46, secondary 8.73%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_221 | PASS | Recomputed and confirmed: ad_139 in Northeast $75 (primary $5.97, secondary 9.15%); ad_140 in West Coast $40 (primary $7.97, secondary 8.93%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_222 | PASS | Recomputed and confirmed: ad_50 in Northeast $125 (primary $1,441.38, secondary 7.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_224 | PASS | Recomputed and confirmed: ad_97 in Colorado $45 (primary $5.50, secondary 7.69%); ad_98 in Texas $75 (primary $8.47, secondary 6.76%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_225 | PASS | Recomputed and confirmed: ad_71 in Nashik $75 (primary $6.79, secondary 7.96%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_226 | PASS | Recomputed and confirmed: ad_76 in Greater London $155 (primary $5.71, secondary 16.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_227 | PASS | Recomputed and confirmed: ad_124 in New York $77 (primary $409.79, secondary 5.83%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_228 | PASS | Recomputed and confirmed: ad_198 in Northeast $145 (primary $20.56, secondary 7.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_229 | PASS | Recomputed and confirmed: ad_21 in Greater London $135 (primary $8.03, secondary 4.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_231 | PASS | Recomputed and confirmed: ad_25 in United States $140 (primary $5.23, secondary 6.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_232 | PASS | Recomputed and confirmed: ad_101 in Los Angeles $67 (primary $10.01, secondary 5.94%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_233 | PASS | Recomputed and confirmed: ad_28 in Dallas–Fort Worth $96 (primary $3.58, secondary 7.55%); ad_29 in Houston $75 (primary $4.43, secondary 7.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_234 | PASS | Recomputed and confirmed: ad_114 in Northeast $145 (primary $5.25, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_235 | PASS | Recomputed and confirmed: ad_55 in Northeast $65 (primary $9.86, secondary 18.06%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_236 | PASS | Recomputed and confirmed: ad_13 in Seattle $105 (primary $6.41, secondary 7.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_237 | PASS | Recomputed and confirmed: ad_23 in Greater London $135 (primary $5.14, secondary 4.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_238 | PASS | Recomputed and confirmed: ad_97 in Colorado $130 (primary $6.01, secondary 7.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_240 | PASS | Recomputed and confirmed: ad_135 in Northeast $125 (primary $5.60, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_241 | PASS | Recomputed and confirmed: ad_211 in United States $140 (primary $8.21, secondary 5.56%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_242 | PASS | Recomputed and confirmed: ad_97 in Colorado $130 (primary $4.27, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_243 | PASS | Recomputed and confirmed: ad_123 in New York $155 (primary $7,094.28, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_244 | PASS | Recomputed and confirmed: ad_150 in United States $140 (primary $3.10, secondary 6.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_245 | PASS | Recomputed and confirmed: ad_33 in Mumbai $150 (primary $216.25, secondary 7.63%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_246 | PASS | Recomputed and confirmed: ad_206 in Northeast $125 (primary $15.26, secondary 8.96%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_247 | PASS | Recomputed and confirmed: ad_132 in Texas $107 (primary 98, secondary 7.04%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_249 | PASS | Recomputed and confirmed: ad_192 in Seattle $130 (primary $21.19, secondary 5.13%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_250 | PASS | Recomputed and confirmed: ad_161 in Northeast $130 (primary $3.88, secondary 19.09%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_251 | PASS | Recomputed and confirmed: ad_183 in Northeast $160 (primary $3.70, secondary 8.77%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_253 | PASS | Recomputed and confirmed: ad_67 in Greater London $145 (primary $4.75, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_254 | PASS | Recomputed and confirmed: ad_128 in Northeast $80 (primary $6.29, secondary 8.11%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_255 | PASS | Recomputed and confirmed: ad_61 in US Eastern $135 (primary $2.79, secondary 9.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_256 | PASS | Recomputed and confirmed: ad_86 in Hyderabad $60 (primary $4.08, secondary 7.14%); ad_86 in Pune $35 (primary $7.58, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_257 | PASS | Recomputed and confirmed: ad_63 in designated area A $140 (primary $7.75, secondary 1.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_258 | PASS | Recomputed and confirmed: ad_108 in US Eastern $70 (primary $6.04, secondary 0.00%); ad_108 in US Pacific $35 (primary $14.67, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_260 | PASS | Recomputed and confirmed: ad_47 in Northeast $60 (primary $5.29, secondary 5.31%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_261 | PASS | Recomputed and confirmed: ad_05 in New York City $60 (primary $3.13, secondary 9.38%); ad_05 in Chicago $35 (primary $5.81, secondary 9.73%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_263 | PASS | Recomputed and confirmed: ad_61 in US Eastern $67 (primary $7.16, secondary 10.11%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_264 | PASS | Recomputed and confirmed: ad_24 in United States $80 (primary $5.60, secondary 4.60%); ad_25 in Canada $60 (primary $8.00, secondary 5.68%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_265 | PASS | Recomputed and confirmed: ad_33 in Mumbai $75 (primary $3.08, secondary 7.55%); ad_34 in Delhi NCR $35 (primary $5.95, secondary 7.76%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_266 | PASS | Recomputed and confirmed: ad_54 in Northeast $65 (primary $7.02, secondary 17.97%); ad_55 in West Coast $35 (primary $24.25, secondary 17.71%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_267 | PASS | Recomputed and confirmed: ad_47 in Northeast $120 (primary $3.88, secondary 6.12%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_268 | PASS | Recomputed and confirmed: ad_202 in Northeast $130 (primary $8.92, secondary 8.20%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_270 | PASS | Recomputed and confirmed: ad_102 in Los Angeles $135 (primary $8.92, secondary 5.08%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_272 | PASS | Recomputed and confirmed: ad_11 in Twin Cities $125 (primary 195, secondary 4.17%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_273 | PASS | Recomputed and confirmed: ad_50 in Northeast $125 (primary $5,450.88, secondary 4.44%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_274 | PASS | Recomputed and confirmed: ad_01 in New York City $120 (primary $6.30, secondary 9.09%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_275 | PASS | Recomputed and confirmed: ad_76 in Greater London $130 (primary $6.32, secondary 13.64%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_276 | PASS | Recomputed and confirmed: ad_46 in Northeast $120 (primary $4.45, secondary 5.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_277 | PASS | Recomputed and confirmed: ad_139 in Northeast $130 (primary $4.51, secondary 10.53%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_281 | PASS | Recomputed and confirmed: ad_136 in Northeast $62 (primary $11.88, secondary 10.47%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_282 | PASS | Recomputed and confirmed: ad_34 in Mumbai $150 (primary $443.38, secondary 7.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_283 | PASS | Recomputed and confirmed: ad_41 in California $160 (primary $6.92, secondary 7.69%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_285 | PASS | Recomputed and confirmed: ad_123 in New York $155 (primary $7,162.20, secondary 4.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_287 | PASS | Recomputed and confirmed: ad_72 in Parbhani $150 (primary $5.52, secondary 7.50%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_288 | PASS | Recomputed and confirmed: ad_28 in Dallas–Fort Worth $145 (primary $5.40, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_289 | PASS | Recomputed and confirmed: ad_136 in Northeast $125 (primary $3.11, secondary 9.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_290 | PASS | Recomputed and confirmed: ad_128 in Midwest $80 (primary $7.21, secondary 7.59%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_291 | PASS | Recomputed and confirmed: ad_128 in Northeast $160 (primary $610.28, secondary 7.46%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_293 | PASS | Recomputed and confirmed: ad_13 in Seattle $60 (primary 23, secondary 8.00%); ad_12 in Boston $60 (primary 18, secondary 8.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_294 | PASS | Recomputed and confirmed: ad_152 in Dallas–Fort Worth $145 (primary $3.84, secondary 8.66%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_295 | PASS | Recomputed and confirmed: ad_01 in New York City $120 (primary $3.71, secondary 9.24%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_296 | PASS | Recomputed and confirmed: ad_124 in New York $155 (primary $3,709.92, secondary 4.17%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_297 | PASS | Recomputed and confirmed: ad_127 in Northeast $160 (primary $6.28, secondary 8.21%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_298 | PASS | Recomputed and confirmed: ad_34 in Mumbai $75 (primary $8.90, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_299 | PASS | Recomputed and confirmed: ad_135 in Northeast $125 (primary $4.47, secondary 12.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_300 | PASS | Recomputed and confirmed: ad_107 in US Eastern $140 (primary $4.35, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_302 | PASS | Recomputed and confirmed: ad_117 in California $150 (primary $10.67, secondary 9.32%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_303 | PASS | Recomputed and confirmed: ad_33 in Mumbai $150 (primary $4.42, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_304 | PASS | Recomputed and confirmed: ad_124 in New York $155 (primary $3,132.78, secondary 4.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_305 | PASS | Recomputed and confirmed: ad_213 in New York City $120 (primary $14.07, secondary 8.82%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_306 | PASS | Recomputed and confirmed: ad_63 in designated area A $140 (primary $4.86, secondary 2.56%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_307 | PASS | Recomputed and confirmed: ad_42 in California $151 (primary 130, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_308 | PASS | Recomputed and confirmed: ad_131 in Texas $112 (primary 70, secondary 7.92%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_309 | PASS | Recomputed and confirmed: ad_38 in California $155 (primary $7.40, secondary 6.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_311 | PASS | Recomputed and confirmed: ad_132 in Texas $60 (primary $10.47, secondary 8.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_312 | PASS | Recomputed and confirmed: ad_67 in Greater London $145 (primary $4.75, secondary 5.56%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_313 | PASS | Recomputed and confirmed: ad_81 in Atlanta $95 (primary $4.10, secondary 6.67%); ad_82 in Chicago $65 (primary $5.90, secondary 7.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_314 | PASS | Recomputed and confirmed: ad_139 in Northeast $130 (primary $4.53, secondary 10.53%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_315 | PASS | Recomputed and confirmed: ad_117 in California $150 (primary $4.26, secondary 7.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_316 | PASS | Recomputed and confirmed: ad_25 in Canada $140 (primary $2.57, secondary 5.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_317 | PASS | Recomputed and confirmed: ad_151 in Dallas–Fort Worth $145 (primary $4.40, secondary 8.73%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_318 | PASS | Recomputed and confirmed: ad_154 in California $155 (primary $3.83, secondary 6.90%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_319 | PASS | Recomputed and confirmed: ad_37 in California $92 (primary $8.15, secondary 6.25%); ad_38 in New York $63 (primary $12.91, secondary 5.59%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_320 | PASS | Recomputed and confirmed: ad_117 in California $55 (primary $3.18, secondary 6.45%); ad_118 in Florida $85 (primary $4.66, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_322 | PASS | Recomputed and confirmed: ad_102 in Los Angeles $135 (primary $4.34, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_323 | PASS | Recomputed and confirmed: ad_05 in New York City $120 (primary $6.58, secondary 9.62%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_325 | PASS | Recomputed and confirmed: ad_46 in Northeast $120 (primary $4.86, secondary 4.08%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_326 | PASS | Recomputed and confirmed: ad_61 in US Eastern $135 (primary $4.81, secondary 8.20%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_327 | PASS | Recomputed and confirmed: ad_86 in Hyderabad $60 (primary $6.33, secondary 8.22%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_328 | PASS | Recomputed and confirmed: ad_117 in California $90 (primary $3.80, secondary 6.45%); ad_118 in Florida $60 (primary $5.57, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_329 | PASS | Recomputed and confirmed: ad_72 in Parbhani $150 (primary $2.80, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_330 | PASS | Recomputed and confirmed: ad_21 in Greater London $67 (primary $6.47, secondary 4.08%); ad_23 in West Midlands $35 (primary $19.24, secondary 6.12%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_331 | PASS | Recomputed and confirmed: ad_85 in Hyderabad $120 (primary $5.30, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_332 | PASS | Recomputed and confirmed: ad_46 in Northeast $70 (primary $4.83, secondary 3.03%); ad_47 in West Coast $35 (primary $6.45, secondary 5.26%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_333 | PASS | Recomputed and confirmed: ad_72 in Parbhani $85 (primary $5.21, secondary 8.00%); ad_71 in Nashik $50 (primary $6.78, secondary 9.09%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_334 | PASS | Recomputed and confirmed: ad_23 in Greater London $67 (primary $6.15, secondary 5.26%); ad_23 in West Midlands $35 (primary $18.30, secondary 6.12%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_335 | PASS | Recomputed and confirmed: ad_34 in Delhi NCR $75 (primary $6.89, secondary 7.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_336 | PASS | Recomputed and confirmed: ad_63 in designated area A $140 (primary $4.34, secondary 2.56%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_337 | PASS | Recomputed and confirmed: ad_149 in United States $140 (primary $3.37, secondary 7.26%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_339 | PASS | Recomputed and confirmed: ad_50 in Northeast $125 (primary $8,771.85, secondary 5.34%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_340 | PASS | Recomputed and confirmed: ad_113 in Northeast $145 (primary $5.94, secondary 6.45%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_342 | PASS | Recomputed and confirmed: ad_101 in Los Angeles $135 (primary $6.62, secondary 5.58%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_343 | PASS | Recomputed and confirmed: ad_82 in Atlanta $160 (primary $417.76, secondary 7.23%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_346 | PASS | Recomputed and confirmed: ad_93 in California $125 (primary $2,902.86, secondary 7.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_347 | PASS | Recomputed and confirmed: ad_155 in California $155 (primary $3.17, secondary 6.80%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_348 | PASS | Recomputed and confirmed: ad_33 in Mumbai $150 (primary $6.16, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_349 | PASS | Recomputed and confirmed: ad_25 in United States $140 (primary $7.01, secondary 80.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_350 | PASS | Recomputed and confirmed: ad_81 in Atlanta $160 (primary $3.52, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_351 | PASS | Recomputed and confirmed: ad_38 in California $155 (primary $3.91, secondary 6.06%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_352 | PASS | Recomputed and confirmed: ad_28 in Dallas–Fort Worth $69 (primary $3.58, secondary 7.55%); ad_29 in Houston $75 (primary $4.43, secondary 7.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_353 | PASS | Recomputed and confirmed: ad_107 in US Eastern $70 (primary $6.36, secondary 0.00%); ad_108 in US Pacific $35 (primary $15.43, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_354 | PASS | Recomputed and confirmed: ad_54 in Northeast $130 (primary $4.93, secondary 18.42%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_355 | PASS | Recomputed and confirmed: ad_187 in Northeast $130 (primary $3.55, secondary 10.48%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_358 | PASS | Recomputed and confirmed: ad_140 in Northeast $130 (primary $5.51, secondary 84.44%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_359 | PASS | Recomputed and confirmed: ad_117 in California $150 (primary $4.72, secondary 8.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_360 | PASS | Recomputed and confirmed: ad_68 in Greater London $145 (primary $3.19, secondary 6.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_361 | PASS | Recomputed and confirmed: ad_85 in Hyderabad $120 (primary $3.79, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_362 | PASS | Recomputed and confirmed: ad_37 in California $155 (primary $5.70, secondary 5.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_364 | PASS | Recomputed and confirmed: ad_123 in New York $155 (primary $10,023.72, secondary 4.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_365 | PASS | Recomputed and confirmed: ad_127 in Northeast $160 (primary $4.79, secondary 6.38%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_366 | PASS | Recomputed and confirmed: ad_29 in Dallas–Fort Worth $72 (primary $10.26, secondary 7.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_367 | PASS | Recomputed and confirmed: ad_12 in Boston $65 (primary $8.16, secondary 6.45%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_370 | PASS | Recomputed and confirmed: ad_42 in Texas $80 (primary $5.67, secondary 4.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_371 | PASS | Recomputed and confirmed: ad_75 in Greater London $155 (primary $5.01, secondary 14.29%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_372 | PASS | Recomputed and confirmed: ad_118 in California $150 (primary $4.69, secondary 6.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_374 | PASS | Recomputed and confirmed: ad_33 in Mumbai $88 (primary $5.00, secondary 6.38%); ad_34 in Delhi NCR $82 (primary $7.14, secondary 6.82%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_375 | PASS | Recomputed and confirmed: ad_113 in Northeast $82 (primary $6.51, secondary 7.69%); ad_114 in West Coast $48 (primary $10.06, secondary 7.45%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_376 | PASS | Recomputed and confirmed: ad_205 in US Eastern $140 (primary $7.87, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_377 | PASS | Recomputed and confirmed: ad_13 in Seattle $130 (primary $4.42, secondary 6.52%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_378 | PASS | Recomputed and confirmed: ad_175 in Los Angeles $135 (primary $3.93, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_379 | PASS | Recomputed and confirmed: ad_207 in Northeast $125 (primary $11.27, secondary 8.70%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_380 | PASS | Recomputed and confirmed: ad_21 in Greater London $135 (primary $9.62, secondary 88.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_382 | PASS | Recomputed and confirmed: ad_107 in US Eastern $140 (primary $6.95, secondary 95.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_383 | PASS | Recomputed and confirmed: ad_85 in Hyderabad $70 (primary $2.12, secondary 7.97%); ad_86 in Pune $50 (primary $2.72, secondary 7.79%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_384 | PASS | Recomputed and confirmed: ad_92 in California $125 (primary $4.72, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_385 | PASS | Recomputed and confirmed: ad_98 in Texas $65 (primary $7.98, secondary 6.45%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_386 | PASS | Recomputed and confirmed: ad_107 in US Eastern $80 (primary $3.47, secondary 0.00%); ad_108 in US Pacific $60 (primary $4.57, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_387 | PASS | Recomputed and confirmed: ad_81 in Atlanta $160 (primary $4.57, secondary 7.27%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_388 | PASS | Recomputed and confirmed: ad_216 in Hyderabad $120 (primary $5.47, secondary 7.46%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_389 | PASS | Recomputed and confirmed: ad_54 in Northeast $130 (primary $4.17, secondary 75.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_390 | PASS | Recomputed and confirmed: ad_118 in California $75 (primary $7.46, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_391 | PASS | Recomputed and confirmed: ad_221 in Atlanta $160 (primary $8.10, secondary 6.38%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_392 | PASS | Recomputed and confirmed: ad_24 in United States $80 (primary $5.69, secondary 4.60%); ad_25 in Canada $45 (primary $8.14, secondary 5.68%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_393 | PASS | Recomputed and confirmed: ad_144 in New York City $120 (primary $3.57, secondary 10.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_394 | PASS | Recomputed and confirmed: ad_193 in Seattle $130 (primary $15.62, secondary 6.54%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_395 | PASS | Recomputed and confirmed: ad_86 in Hyderabad $120 (primary $5.30, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_396 | PASS | Recomputed and confirmed: ad_46 in Northeast $60 (primary $3.60, secondary 6.06%); ad_47 in West Coast $35 (primary $7.26, secondary 4.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_397 | PASS | Recomputed and confirmed: ad_209 in Northeast $160 (primary $10.55, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_398 | PASS | Recomputed and confirmed: ad_135 in Northeast $125 (primary $4.06, secondary 9.72%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_399 | PASS | Recomputed and confirmed: ad_123 in New York $155 (primary $2,356.60, secondary 6.61%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_400 | PASS | Recomputed and confirmed: ad_46 in Northeast $120 (primary $5.85, secondary 5.56%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_401 | PASS | Recomputed and confirmed: ad_46 in Northeast $70 (primary $4.52, secondary 3.03%); ad_47 in West Coast $50 (primary $6.03, secondary 5.26%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_402 | PASS | Recomputed and confirmed: ad_67 in Greater London $52 (primary $7.02, secondary 5.33%); ad_68 in West Midlands $83 (primary $10.54, secondary 4.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_404 | PASS | Recomputed and confirmed: ad_67 in Greater London $87 (primary $6.77, secondary 5.33%); ad_68 in West Midlands $58 (primary $10.16, secondary 4.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_406 | PASS | Recomputed and confirmed: ad_114 in Northeast $72 (primary $8.37, secondary 7.48%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_407 | PASS | Recomputed and confirmed: ad_51 in Northeast $125 (primary $1,315.51, secondary 4.92%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_408 | PASS | Recomputed and confirmed: ad_114 in Northeast $145 (primary $6.17, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_409 | PASS | Recomputed and confirmed: ad_212 in New York City $120 (primary $19.15, secondary 9.80%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_411 | PASS | Recomputed and confirmed: ad_171 in Hyderabad $120 (primary $3.81, secondary 9.09%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_412 | PASS | Recomputed and confirmed: ad_146 in Seattle $130 (primary $4.58, secondary 8.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_413 | PASS | Recomputed and confirmed: ad_127 in Northeast $160 (primary $4.66, secondary 8.11%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_414 | PASS | Recomputed and confirmed: ad_92 in California $73 (primary $3.54, secondary 7.55%); ad_93 in New York $70 (primary $4.84, secondary 8.16%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_415 | PASS | Recomputed and confirmed: ad_166 in Greater London $145 (primary $4.24, secondary 6.60%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_416 | PASS | Recomputed and confirmed: ad_107 in US Eastern $80 (primary $3.62, secondary 0.00%); ad_108 in US Pacific $45 (primary $4.76, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_417 | PASS | Recomputed and confirmed: ad_24 in United States $140 (primary $4.00, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_418 | PASS | Recomputed and confirmed: ad_72 in Parbhani $150 (primary $3.78, secondary 7.56%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_419 | PASS | Recomputed and confirmed: ad_01 in New York City $60 (primary $3.56, secondary 9.46%); ad_05 in Chicago $35 (primary $6.62, secondary 9.73%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_421 | PASS | Recomputed and confirmed: ad_24 in United States $140 (primary $5.38, secondary 5.83%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_422 | PASS | Recomputed and confirmed: ad_01 in New York City $120 (primary $4.18, secondary 9.52%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_423 | PASS | Recomputed and confirmed: ad_64 in designated area B $70 (primary $5.40, secondary 1.92%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_424 | PASS | Recomputed and confirmed: ad_157 in Northeast $120 (primary $5.04, secondary 7.07%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_425 | PASS | Recomputed and confirmed: ad_97 in Colorado $130 (primary $5.66, secondary 8.51%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_426 | PASS | Recomputed and confirmed: ad_21 in Greater London $58 (primary $4.67, secondary 5.88%); ad_23 in West Midlands $77 (primary $6.22, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_427 | PASS | Recomputed and confirmed: ad_185 in Northeast $125 (primary $2.72, secondary 10.87%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_429 | PASS | Funding nothing is right: ad_107 in US Eastern: it does not pass the secondary limit; ad_108 in US Eastern: it does not pass the secondary limit. | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_430 | PASS | Recomputed and confirmed: ad_67 in Greater London $72 (primary $4.80, secondary 4.65%); ad_68 in West Midlands $35 (primary $11.67, secondary 5.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_431 | PASS | Recomputed and confirmed: ad_24 in United States $140 (primary $9.44, secondary 85.71%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_432 | PASS | Recomputed and confirmed: ad_23 in Greater London $67 (primary $8.13, secondary 6.06%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_433 | PASS | Recomputed and confirmed: ad_24 in United States $110 (primary $5.29, secondary 5.56%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_434 | PASS | Recomputed and confirmed: ad_64 in designated area B $140 (primary $5.68, secondary 2.63%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_435 | PASS | Recomputed and confirmed: ad_220 in Atlanta $160 (primary $6.04, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_436 | PASS | Recomputed and confirmed: ad_68 in West Midlands $72 (primary $8.62, secondary 6.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_437 | PASS | Recomputed and confirmed: ad_127 in Northeast $160 (primary $5.83, secondary 8.79%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_438 | PASS | Recomputed and confirmed: ad_163 in US Eastern $135 (primary $3.83, secondary 10.81%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_440 | PASS | Recomputed and confirmed: ad_29 in Dallas–Fort Worth $138 (primary 64, secondary 7.46%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_441 | PASS | Recomputed and confirmed: ad_47 in Northeast $60 (primary $3.62, secondary 5.84%); ad_47 in West Coast $35 (primary $7.30, secondary 4.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_442 | PASS | Recomputed and confirmed: ad_13 in Seattle $42 (primary 23, secondary 8.00%); ad_12 in Boston $58 (primary 18, secondary 8.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_443 | PASS | Recomputed and confirmed: ad_63 in designated area A $140 (primary $4.27, secondary 2.54%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_444 | PASS | Recomputed and confirmed: ad_85 in Hyderabad $60 (primary $3.83, secondary 7.65%); ad_86 in Pune $35 (primary $7.12, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_446 | PASS | Recomputed and confirmed: ad_102 in Los Angeles $51 (primary $5.05, secondary 4.17%); ad_101 in Orange County $71 (primary $7.07, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_447 | PASS | Recomputed and confirmed: ad_05 in New York City $120 (primary $3.09, secondary 10.47%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_448 | PASS | Recomputed and confirmed: ad_97 in Colorado $130 (primary $5.88, secondary 8.51%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_449 | PASS | Recomputed and confirmed: ad_173 in California $125 (primary $5.32, secondary 9.17%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_450 | PASS | Recomputed and confirmed: ad_128 in Northeast $160 (primary $4.99, secondary 8.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_451 | PASS | Recomputed and confirmed: ad_50 in Northeast $125 (primary $1,568.88, secondary 5.77%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_452 | PASS | Recomputed and confirmed: ad_72 in Parbhani $150 (primary $5.09, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_453 | PASS | Recomputed and confirmed: ad_98 in Colorado $130 (primary $5.10, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_454 | PASS | Recomputed and confirmed: ad_215 in California $155 (primary $7.04, secondary 5.97%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_455 | PASS | Recomputed and confirmed: ad_217 in Hyderabad $120 (primary $7.38, secondary 7.81%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_456 | PASS | Recomputed and confirmed: ad_194 in California $160 (primary $11.24, secondary 7.46%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_457 | PASS | Recomputed and confirmed: ad_167 in Nashik $150 (primary $4.35, secondary 8.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_458 | PASS | Recomputed and confirmed: ad_159 in Northeast $125 (primary $3,457.72, secondary 7.08%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_459 | PASS | Recomputed and confirmed: ad_24 in United States $110 (primary $5.29, secondary 4.65%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_460 | PASS | Recomputed and confirmed: ad_123 in New York $155 (primary $10,758.02, secondary 5.77%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_461 | PASS | Recomputed and confirmed: ad_97 in Colorado $130 (primary $3.69, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_462 | PASS | Recomputed and confirmed: ad_11 in Chicago $62 (primary 110, secondary 2.53%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_463 | PASS | Recomputed and confirmed: ad_92 in California $62 (primary $3.31, secondary 6.67%); ad_93 in New York $35 (primary $6.40, secondary 4.76%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_464 | PASS | Recomputed and confirmed: ad_11 in Twin Cities $125 (primary 92, secondary 3.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_465 | PASS | Recomputed and confirmed: ad_37 in California $57 (primary $7.04, secondary 6.25%); ad_38 in New York $88 (primary $11.14, secondary 5.59%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_466 | PASS | Recomputed and confirmed: ad_11 in Twin Cities $125 (primary 153, secondary 4.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_467 | PASS | Recomputed and confirmed: ad_13 in Seattle $130 (primary $6.32, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_468 | PASS | Recomputed and confirmed: ad_123 in New York $155 (primary $9,821.90, secondary 4.76%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_469 | PASS | Recomputed and confirmed: ad_37 in California $155 (primary $5.31, secondary 5.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_470 | PASS | Funding nothing is right: ad_102: no booking has positive value; ad_101: no booking has positive value. | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_471 | PASS | Recomputed and confirmed: ad_153 in Mumbai $150 (primary $5.33, secondary 9.20%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_472 | PASS | Recomputed and confirmed: ad_51 in Northeast $62 (primary $4,230.40, secondary 5.45%); ad_51 in Midwest $35 (primary $2,323.84, secondary 5.43%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_473 | PASS | Recomputed and confirmed: ad_38 in New York $77 (primary $14.10, secondary 5.26%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_474 | PASS | Recomputed and confirmed: ad_182 in New York $155 (primary $6,749.68, secondary 7.53%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_477 | PASS | Recomputed and confirmed: ad_12 in Seattle $116 (primary 187, secondary 7.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_479 | PASS | Recomputed and confirmed: ad_181 in California $150 (primary $5.87, secondary 8.74%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_480 | PASS | Recomputed and confirmed: ad_58 in US Eastern $135 (primary $5.17, secondary 8.75%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_481 | PASS | Recomputed and confirmed: ad_107 in US Eastern $140 (primary $3.73, secondary 2.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_482 | PASS | Recomputed and confirmed: ad_101 in Los Angeles $67 (primary $11.25, secondary 5.94%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_483 | PASS | Recomputed and confirmed: ad_67 in Greater London $145 (primary $5.55, secondary 4.44%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_484 | PASS | Recomputed and confirmed: ad_63 in designated area A $140 (primary $5.21, secondary 2.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_485 | PASS | Recomputed and confirmed: ad_46 in Northeast $120 (primary $4.80, secondary 4.08%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_486 | PASS | Recomputed and confirmed: ad_165 in designated area A $140 (primary $3.25, secondary 4.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_487 | PASS | Recomputed and confirmed: ad_05 in New York City $60 (primary $8.12, secondary 9.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_488 | PASS | Recomputed and confirmed: ad_75 in Greater London $155 (primary $3.23, secondary 15.62%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_490 | PASS | Recomputed and confirmed: ad_75 in Greater London $85 (primary $4.52, secondary 16.00%); ad_76 in West Midlands $78 (primary $6.50, secondary 15.22%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_491 | PASS | Recomputed and confirmed: ad_132 in Texas $120 (primary $3.56, secondary 7.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_492 | PASS | Recomputed and confirmed: ad_124 in Massachusetts $77 (primary $7,624.68, secondary 4.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_494 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $125 (primary 320, secondary 2.70%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_495 | PASS | Recomputed and confirmed: ad_131 in Texas $70 (primary $6.50, secondary 8.33%); ad_132 in New York $50 (primary $9.10, secondary 6.94%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_497 | PASS | Recomputed and confirmed: ad_113 in Northeast $145 (primary $4.48, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_498 | PASS | Recomputed and confirmed: ad_68 in Greater London $72 (primary $8.60, secondary 5.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_499 | PASS | Recomputed and confirmed: ad_41 in California $160 (primary $4.44, secondary 7.94%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_500 | PASS | Recomputed and confirmed: ad_139 in Northeast $75 (primary $5.21, secondary 9.15%); ad_140 in West Coast $55 (primary $6.95, secondary 8.93%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_501 | PASS | Recomputed and confirmed: ad_164 in designated area A $140 (primary $3.19, secondary 3.74%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_502 | PASS | Recomputed and confirmed: ad_01 in New York City $120 (primary $5.34, secondary 9.09%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_503 | PASS | Recomputed and confirmed: ad_186 in Northeast $125 (primary $3.12, secondary 11.46%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_505 | PASS | Recomputed and confirmed: ad_117 in California $75 (primary $3.62, secondary 7.59%); ad_118 in Florida $35 (primary $7.70, secondary 7.28%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_507 | PASS | Recomputed and confirmed: ad_37 in California $155 (primary $5.47, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_510 | PASS | Recomputed and confirmed: ad_132 in Texas $120 (primary $6.05, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_512 | PASS | Recomputed and confirmed: ad_11 in Twin Cities $62 (primary 238, secondary 3.70%); ad_11 in Chicago $35 (primary 112, secondary 3.45%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_513 | PASS | Funding nothing is right: ad_102 in Los Angeles: its creative does not meet the placement rule; ad_101 in Los Angeles: it does not pass the secondary limit. | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_514 | PASS | Recomputed and confirmed: ad_93 in New York $62 (primary $6.15, secondary 7.64%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_515 | PASS | Recomputed and confirmed: ad_72 in Parbhani $85 (primary $5.11, secondary 8.00%); ad_71 in Nashik $65 (primary $6.65, secondary 9.09%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_516 | PASS | Recomputed and confirmed: ad_11 in Twin Cities $125 (primary 170, secondary 2.94%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_517 | PASS | Recomputed and confirmed: ad_33 in Mumbai $150 (primary $3.66, secondary 6.06%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_518 | PASS | Recomputed and confirmed: ad_127 in Northeast $160 (primary $308.56, secondary 7.69%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_519 | PASS | Recomputed and confirmed: ad_24 in United States $140 (primary $2.73, secondary 6.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_520 | PASS | Recomputed and confirmed: ad_13 in Seattle $123 (primary 91, secondary 7.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_521 | PASS | Recomputed and confirmed: ad_75 in Greater London $155 (primary $4.40, secondary 18.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_522 | PASS | Recomputed and confirmed: ad_93 in California $62 (primary $8.20, secondary 7.69%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_523 | PASS | Recomputed and confirmed: ad_85 in Hyderabad $70 (primary $2.19, secondary 7.97%); ad_86 in Pune $35 (primary $2.82, secondary 7.79%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_525 | PASS | Recomputed and confirmed: ad_108 in US Eastern $70 (primary $5.27, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_526 | PASS | Recomputed and confirmed: ad_97 in Colorado $65 (primary $5.87, secondary 5.88%); ad_98 in Texas $35 (primary $17.46, secondary 6.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_528 | PASS | Recomputed and confirmed: ad_174 in Colorado $130 (primary $3.31, secondary 8.85%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_529 | PASS | Recomputed and confirmed: ad_93 in California $62 (primary $3.19, secondary 7.50%); ad_93 in New York $35 (primary $6.15, secondary 4.76%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_531 | PASS | Recomputed and confirmed: ad_177 in US Eastern $140 (primary $4.11, secondary 1.18%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_532 | PASS | Recomputed and confirmed: ad_11 in Twin Cities $125 (primary $3,538.44, secondary 3.85%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_533 | PASS | Recomputed and confirmed: ad_41 in California $60 (primary $4.63, secondary 5.56%); ad_42 in Texas $90 (primary $6.79, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_534 | PASS | Recomputed and confirmed: ad_131 in Texas $120 (primary $7.54, secondary 8.33%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_535 | PASS | Recomputed and confirmed: ad_63 in designated area A $140 (primary $4.72, secondary 2.31%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_536 | PASS | Recomputed and confirmed: ad_204 in US Eastern $140 (primary $10.65, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_537 | PASS | Recomputed and confirmed: ad_55 in Northeast $65 (primary $7.39, secondary 15.56%); ad_55 in West Coast $35 (primary $25.51, secondary 17.71%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_538 | PASS | Recomputed and confirmed: ad_23 in Greater London $135 (primary $3.18, secondary 3.51%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_539 | PASS | Recomputed and confirmed: ad_143 in New York City $120 (primary $3.67, secondary 11.02%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_541 | PASS | Recomputed and confirmed: ad_139 in Northeast $130 (primary $6.55, secondary 10.87%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_542 | PASS | Recomputed and confirmed: ad_108 in US Eastern $140 (primary $5.15, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_543 | PASS | Recomputed and confirmed: ad_85 in Hyderabad $120 (primary $5.01, secondary 7.38%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_544 | PASS | Recomputed and confirmed: ad_117 in California $150 (primary $4.69, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_545 | PASS | Recomputed and confirmed: ad_98 in Colorado $65 (primary $10.79, secondary 7.95%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_546 | PASS | Recomputed and confirmed: ad_29 in Dallas–Fort Worth $72 (primary $4.12, secondary 8.51%); ad_29 in Houston $35 (primary $7.42, secondary 5.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_547 | PASS | Recomputed and confirmed: ad_124 in New York $155 (primary $8,062.72, secondary 5.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_548 | PASS | Recomputed and confirmed: ad_113 in Northeast $145 (primary $3.55, secondary 7.29%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_550 | PASS | Recomputed and confirmed: ad_145 in Twin Cities $125 (primary 154, secondary 5.36%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_551 | PASS | Recomputed and confirmed: ad_136 in Northeast $125 (primary $6.03, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_552 | PASS | Recomputed and confirmed: ad_63 in designated area A $70 (primary $5.33, secondary 2.56%); ad_64 in designated area B $35 (primary $14.15, secondary 1.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_553 | PASS | Recomputed and confirmed: ad_139 in Northeast $130 (primary $4.60, secondary 12.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_554 | PASS | Recomputed and confirmed: ad_114 in Northeast $145 (primary $4.79, secondary 7.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_555 | PASS | Recomputed and confirmed: ad_64 in designated area A $70 (primary $9.24, secondary 2.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_556 | PASS | Recomputed and confirmed: ad_28 in Dallas–Fort Worth $72 (primary $4.20, secondary 8.06%); ad_29 in Houston $35 (primary $7.55, secondary 5.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_557 | PASS | Recomputed and confirmed: ad_51 in Midwest $62 (primary $4,232.93, secondary 5.56%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_559 | PASS | Recomputed and confirmed: ad_51 in Northeast $62 (primary $222.94, secondary 5.68%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_561 | PASS | Recomputed and confirmed: ad_67 in Greater London $145 (primary $6.54, secondary 7.29%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_562 | PASS | Recomputed and confirmed: ad_54 in Northeast $130 (primary $4.27, secondary 20.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_565 | PASS | Recomputed and confirmed: ad_184 in Texas $120 (primary $5.60, secondary 8.77%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_567 | PASS | Recomputed and confirmed: ad_37 in California $155 (primary $8.33, secondary 4.60%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_568 | PASS | Recomputed and confirmed: ad_09 in Twin Cities $125 (primary 21, secondary 2.96%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_569 | PASS | Recomputed and confirmed: ad_51 in Northeast $125 (primary $4,278.95, secondary 4.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_570 | PASS | Recomputed and confirmed: ad_12 in Seattle $130 (primary $7.04, secondary 6.52%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_571 | PASS | Recomputed and confirmed: ad_23 in Greater London $67 (primary $8.80, secondary 6.06%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_572 | PASS | Recomputed and confirmed: ad_131 in Texas $120 (primary $8.48, secondary 7.84%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_573 | PASS | Recomputed and confirmed: ad_113 in Northeast $145 (primary $4.26, secondary 7.32%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_574 | PASS | Recomputed and confirmed: ad_33 in Mumbai $150 (primary $4.55, secondary 5.71%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_575 | PASS | Recomputed and confirmed: ad_34 in Mumbai $75 (primary $3.26, secondary 8.51%); ad_34 in Delhi NCR $35 (primary $6.29, secondary 7.76%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_576 | PASS | Recomputed and confirmed: ad_61 in US Pacific $67 (primary $7.17, secondary 9.21%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_577 | PASS | Recomputed and confirmed: ad_51 in Northeast $125 (primary $3,176.64, secondary 6.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_578 | PASS | Recomputed and confirmed: ad_108 in US Eastern $70 (primary $5.11, secondary 0.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_579 | PASS | Recomputed and confirmed: ad_210 in United States $140 (primary $6.07, secondary 5.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_580 | PASS | Recomputed and confirmed: ad_82 in Atlanta $160 (primary $8.32, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_581 | PASS | Recomputed and confirmed: ad_67 in Greater London $145 (primary $4.48, secondary 5.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_582 | PASS | Recomputed and confirmed: ad_72 in Parbhani $150 (primary $5.63, secondary 7.50%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_584 | PASS | Recomputed and confirmed: ad_42 in California $80 (primary $6.16, secondary 6.25%); ad_42 in Texas $35 (primary $18.32, secondary 7.25%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_585 | PASS | Recomputed and confirmed: ad_118 in California $75 (primary $3.58, secondary 6.67%); ad_118 in Florida $35 (primary $7.61, secondary 7.28%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_586 | PASS | Recomputed and confirmed: ad_75 in Greater London $139 (primary 96, secondary 15.66%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_587 | PASS | Recomputed and confirmed: ad_58 in US Eastern $135 (primary $3.77, secondary 10.42%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_588 | PASS | Recomputed and confirmed: ad_218 in California $125 (primary $7.51, secondary 7.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_589 | PASS | Recomputed and confirmed: ad_50 in Northeast $125 (primary $7,505.12, secondary 5.19%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_590 | PASS | Recomputed and confirmed: ad_131 in Texas $120 (primary $4.96, secondary 10.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_591 | PASS | Recomputed and confirmed: ad_124 in New York $77 (primary $6,110.72, secondary 5.56%); ad_124 in Massachusetts $35 (primary $1,872.64, secondary 4.55%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_592 | PASS | Recomputed and confirmed: ad_75 in Greater London $69 (primary $4.52, secondary 16.00%); ad_76 in West Midlands $78 (primary $6.50, secondary 15.22%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_593 | PASS | Recomputed and confirmed: ad_139 in Northeast $130 (primary $3.76, secondary 10.22%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_595 | PASS | Recomputed and confirmed: ad_71 in Nashik $150 (primary $5.20, secondary 7.69%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_596 | PASS | Recomputed and confirmed: ad_41 in California $160 (primary $7.28, secondary 8.70%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_597 | PASS | Recomputed and confirmed: ad_11 in Twin Cities $62 (primary 12, secondary 3.54%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_598 | PASS | Recomputed and confirmed: ad_33 in Mumbai $60 (primary $5.00, secondary 6.38%); ad_34 in Delhi NCR $82 (primary $7.14, secondary 6.82%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_599 | PASS | Recomputed and confirmed: ad_58 in US Eastern $135 (primary $5.54, secondary 9.68%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_600 | PASS | Recomputed and confirmed: ad_63 in designated area A $50 (primary $3.03, secondary 2.80%); ad_64 in designated area B $80 (primary $4.20, secondary 2.65%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_601 | PASS | Recomputed and confirmed: ad_13 in Seattle $130 (primary $4.58, secondary 6.52%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_602 | PASS | Recomputed and confirmed: ad_131 in Texas $120 (primary $3.49, secondary 4.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_603 | PASS | Recomputed and confirmed: ad_67 in Greater London $145 (primary $5.06, secondary 5.35%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_604 | PASS | Recomputed and confirmed: ad_71 in Nashik $150 (primary $3.93, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_605 | PASS | Recomputed and confirmed: ad_68 in Greater London $72 (primary $4.73, secondary 5.45%); ad_68 in West Midlands $35 (primary $11.50, secondary 5.88%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_606 | PASS | Recomputed and confirmed: ad_50 in Northeast $125 (primary $3,359.50, secondary 4.44%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_607 | PASS | Recomputed and confirmed: ad_37 in California $155 (primary $5.47, secondary 5.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_608 | PASS | Recomputed and confirmed: ad_29 in Dallas–Fort Worth $145 (primary $4.94, secondary 7.47%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_609 | PASS | Recomputed and confirmed: ad_140 in Northeast $65 (primary $8.84, secondary 9.82%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_610 | PASS | Recomputed and confirmed: ad_123 in New York $155 (primary $4,185.28, secondary 5.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_611 | PASS | Recomputed and confirmed: ad_135 in Northeast $125 (primary $3.71, secondary 10.34%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_612 | PASS | Recomputed and confirmed: ad_197 in Dallas–Fort Worth $145 (primary $23.07, secondary 6.45%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_613 | PASS | Recomputed and confirmed: ad_180 in Northeast $145 (primary $4.48, secondary 9.38%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_614 | PASS | Recomputed and confirmed: ad_21 in Greater London $116 (primary $5.35, secondary 5.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_617 | PASS | Recomputed and confirmed: ad_92 in California $125 (primary $3.96, secondary 7.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_618 | PASS | Recomputed and confirmed: ad_41 in California $95 (primary $5.43, secondary 5.56%); ad_42 in Texas $65 (primary $7.96, secondary 6.67%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_619 | PASS | Recomputed and confirmed: ad_82 in Atlanta $80 (primary $8.91, secondary 7.53%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_620 | PASS | Recomputed and confirmed: ad_64 in designated area A $70 (primary $5.84, secondary 2.61%); ad_64 in designated area B $35 (primary $15.51, secondary 1.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_621 | PASS | Recomputed and confirmed: ad_85 in Hyderabad $120 (primary $4.46, secondary 7.08%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_622 | PASS | Recomputed and confirmed: ad_97 in Colorado $130 (primary $5.21, secondary 6.12%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_624 | PASS | Recomputed and confirmed: ad_117 in California $150 (primary $5.88, secondary 7.62%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_625 | PASS | Recomputed and confirmed: ad_76 in Greater London $128 (primary $6.27, secondary 14.29%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_626 | PASS | Recomputed and confirmed: ad_81 in Atlanta $160 (primary $404.00, secondary 8.00%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_627 | PASS | Recomputed and confirmed: ad_203 in Northeast $130 (primary $6.55, secondary 8.16%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_628 | PASS | Recomputed and confirmed: ad_81 in Atlanta $60 (primary $3.91, secondary 6.67%); ad_82 in Chicago $90 (primary $5.62, secondary 7.89%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_629 | PASS | Recomputed and confirmed: ad_76 in West Midlands $77 (primary $4.55, secondary 15.07%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_631 | PASS | Recomputed and confirmed: ad_97 in Colorado $80 (primary $5.36, secondary 7.69%); ad_98 in Texas $50 (primary $8.24, secondary 6.76%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_632 | PASS | Recomputed and confirmed: ad_168 in Greater London $155 (primary $4.44, secondary 17.14%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_634 | PASS | Recomputed and confirmed: ad_37 in California $155 (primary $4.97, secondary 6.19%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_635 | PASS | Recomputed and confirmed: ad_139 in Northeast $130 (primary $5.09, secondary 10.53%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_638 | PASS | Recomputed and confirmed: ad_188 in Nashik $150 (primary $4.28, secondary 8.41%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_639 | PASS | Funding nothing is right: ad_71 in Nashik: its creative does not meet the placement rule; ad_188 in Nashik: its creative does not meet the placement rule. | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_640 | PASS | Recomputed and confirmed: ad_189 in Hyderabad $120 (primary $3.61, secondary 9.09%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_641 | PASS | Recomputed and confirmed: ad_190 in Hyderabad $120 (primary $3.23, secondary 8.85%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_642 | PASS | Recomputed and confirmed: ad_191 in US Eastern $140 (primary $4.03, secondary passes at its worst case). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
| case_643 | PASS | Recomputed and confirmed: ad_107 in US Eastern $140 (primary $8.05, secondary 0.99%). | evidence ✓; metrics ✓; comparisons ✓; decision ✓ |
