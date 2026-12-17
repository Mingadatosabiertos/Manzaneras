# Data dictionary

All tables are **aggregated and preliminary**. They come from a semi-structured survey of **225 neighborhood leaders** (manzaneras / referentas territoriales) in the districts of Florencio Varela, San Martín, Ezeiza and Esteban Echeverría (Buenos Aires province, Argentina). The question-level bases (number of answers) differ per question and are given below.

| File | Question | Base | Notes |
|---|---|---|---|
| `tenure_in_role.csv` | How long have you been a manzanera? | 225 respondents | Percentages as reported; they sum to 99.0 because of rounding and unreported categories. |
| `accompaniment_frequency.csv` | How often have you accompanied or assisted a person in a situation of violence? | 225 respondents | Percentages as reported; they sum to 98. |
| `police_accompaniment_frequency.csv` | How often have you accompanied someone to file a complaint at a police station? | 225 respondents | Percentages as reported; they sum to 99.4. |
| `first_contact_route.csv` | Who do you call or where do you go in a situation of violence? (Q8) | 180 answers | Single main route. The last row groups the remaining categories as in the source report. |
| `alternatives_to_police.csv` | Alternatives to the police for advice or support (Q11) | 204 answers | Multiple answers allowed: percentages do **not** sum to 100. |
| `socioeconomic_conditions.csv` | Conditions of persons in situations of violence | 167 answers | Multiple answers allowed. See caveat below. |
| `barriers_themes.csv` | Barriers to accessing help | n/a | Thematic list. No counts and no verbatim quotes are published. |

## Columns

- `*_en` / `*_es`: label in English / Spanish (the original wording of the survey report).
- `percentage`: share of answers, in percent (0 to 100).
- `responses_n`: number of answers.

## Important caveats

1. **Perspective.** All data reflects the **experience and perceptions of neighborhood leaders**, not self-reports from women in situations of violence. The socioeconomic conditions are what leaders *observe* in the people they accompany.
2. **Who answers.** About half of the respondents have never accompanied someone to a police station (`police_accompaniment_frequency.csv`). Interpret statements about the justice system with that in mind.
3. **Not a representative sample.** The survey covers leaders who attended the cooperative's workshops. It should not be generalized to the whole province.
4. **Ambiguous label.** "Share some workspace" (`Comparten algún espacio de trabajo`) is reproduced as written in the source; its exact meaning should be confirmed with the survey authors before using it analytically.
5. **Preliminary.** Figures may change as the analysis is finalized.
