# Diff Report

- json: `docs/data-spec/scripts/.tmp/02-prompt-master.json`
- md_dir: `docs/data-spec/02-prompt-master-(fixed)/`
- rows checked: 101
- md missing: 0
- files with diffs: 101
- total mismatches: 102


## row 3 A1 -> `field-001-a1.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row3'

## row 4 A2 -> `field-002-a2.md`

- **Notes**
  - xlsx: 'Source: MOE master list. Do NOT send to LLM.'
  - md:   'Source: MOE master list. Do NOT send to LLM. > src: 02-Row4'

## row 5 A4 -> `field-003-a4.md`

- **Notes**
  - xlsx: 'PRIMARY KEY. Tier changed 2→1. Source: MOE DB.'
  - md:   'PRIMARY KEY. Tier changed 2→1. Source: MOE DB. > src: 02-Row5'

## row 6 A5 -> `field-004-a5.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row6'

## row 7 A6 -> `field-005-a6.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row7'

## row 8 A8 -> `field-006-a8.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row8'

## row 9 A9 -> `field-007-a9.md`

- **Notes**
  - xlsx: 'Tier changed 3→2'
  - md:   'Tier changed 3→2 > src: 02-Row9'

## row 10 A10 -> `field-008-a10.md`

- **Notes**
  - xlsx: 'Use web scraper. LLMs hallucinate URLs.'
  - md:   'Use web scraper. LLMs hallucinate URLs. > src: 02-Row10'

## row 11 A11 -> `field-009-a11.md`

- **Notes**
  - xlsx: 'Validate: HTTP HEAD check'
  - md:   'Validate: HTTP HEAD check > src: 02-Row11'

## row 12 A12 -> `field-010-a12.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row12'

## row 13 A13 -> `field-011-a13.md`

- **Notes**
  - xlsx: 'Format fixed: was "200-300 EN words"'
  - md:   'Format fixed: was "200-300 EN words" > src: 02-Row13'

## row 15 B0 -> `field-012-b0.md`

- **Prompt (Chinese)**
  - xlsx: '[COMPUTED FIELD] 根据B1-B4自动计算： ★★★★★=双高A档学校 ★★★★=双高B/C档学校或A档专业群 ★★★=国家示范/骨干或双高B/C专业群 ★★=省级示范/骨干 ★=其他'
  - md:   '[COMPUTED FIELD] 根据 B1, B4, B5 自动计算（B2/B3 编号未启用）： ★★★★★=双高A档学校 ★★★★=双高B/C档学校或A档专业群 ★★★=国家示范/骨干或双高B/C专业群 ★★=省级示范/骨干 ★=其他'
- **Notes**
  - xlsx: 'NEW: Was missing from v1 sheet'
  - md:   'NEW: Was missing from v1 sheet > src: 02-Row15'

## row 16 B1 -> `field-013-b1.md`

- **Notes**
  - xlsx: 'Added option 8. Verify tier against official list.'
  - md:   'Added option 8. Verify tier against official list. > src: 02-Row16'

## row 17 B4 -> `field-014-b4.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row17'

## row 18 B5 -> `field-015-b5.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row18'

## row 20 C1 -> `field-016-c1.md`

- **Notes**
  - xlsx: '[KEPT]'
  - md:   '[KEPT] > src: 02-Row20'

## row 21 C2 -> `field-017-c2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row21'

## row 22 C4 -> `field-018-c4.md`

- **Notes**
  - xlsx: '[MERGED] MERGED old C4 (重点专业) + old C5 (骨干专业). Were separate fields asking nearly identical questions — both are "government-designated quality programs" at different label names. One API call instead of two. Saves 1,554 calls.'
  - md:   '[MERGED] MERGED old C4 (重点专业) + old C5 (骨干专业). Were separate fields asking nearly identical questions — both are "government-designated quality programs" at different label names. One API call instead of two. Saves 1,554 calls. > src: 02-Row22'

## row 23 C5 -> `field-019-c5.md`

- **Notes**
  - xlsx: '[NEW] NEW FIELD. Critical missing data. Most colleges are 3-year, but 2-year, 5-year integrated, and 3+2 pathways exist. Determines visa duration, total cost, and student pipeline eligibility.'
  - md:   '[NEW] NEW FIELD. Critical missing data. Most colleges are 3-year, but 2-year, 5-year integrated, and 3+2 pathways exist. Determines visa duration, total cost, and student pipeline eligibility. > src: 02-Row23'

## row 24 C6 -> `field-020-c6.md`

- **Notes**
  - xlsx: '[NEW] NEW FIELD. THE critical missing field. "2+1" means students spend final year in paid enterprise internships — this IS the business model for Thai student placement. Without this field, cannot distinguish campus-only colleges from work-integrated ones.'
  - md:   '[NEW] NEW FIELD. THE critical missing field. "2+1" means students spend final year in paid enterprise internships — this IS the business model for Thai student placement. Without this field, cannot distinguish campus-only colleges from work-integrated ones. > src: 02-Row24'

## row 25 C7 -> `field-021-c7.md`

- **Notes**
  - xlsx: '[NEW] NEW FIELD. Answers: When does internship start? How long? Paid? School-arranged or self-found? Critical for Thai student internship planning — determines when Alifa can place students and whether they earn income.'
  - md:   '[NEW] NEW FIELD. Answers: When does internship start? How long? Paid? School-arranged or self-found? Critical for Thai student internship planning — determines when Alifa can place students and whether they earn income. > src: 02-Row25'

## row 26 C8 -> `field-022-c8.md`

- **Notes**
  - xlsx: '[NEW] NEW FIELD. Critical gap: B6/E1 tells us if the INSTITUTION accepts intl students, but most colleges only open 3-8 of their 20+ programs to foreigners. Without this, we show 28 programs but the student can only choose 5.'
  - md:   '[NEW] NEW FIELD. Critical gap: B6/E1 tells us if the INSTITUTION accepts intl students, but most colleges only open 3-8 of their 20+ programs to foreigners. Without this, we show 28 programs but the student can only choose 5. > src: 02-Row26'

## row 27 C9 -> `field-023-c9.md`

- **Notes**
  - xlsx: '[RENUMBERED] Was C6. Moved down to group intl-relevant fields together (C8, C9, C10).'
  - md:   '[RENUMBERED] Was C6. Moved down to group intl-relevant fields together (C8, C9, C10). > src: 02-Row27'

## row 28 C10 -> `field-024-c10.md`

- **Notes**
  - xlsx: '[RENUMBERED] Was C7.'
  - md:   '[RENUMBERED] Was C7. > src: 02-Row28'

## row 29 C11 -> `field-025-c11.md`

- **Notes**
  - xlsx: '[EXPANDED] Was C8 "Short-Term Programs". Added 夏令营 and 学期交换 scope. These are X2 visa pathway programs — directly relevant to Thai pipeline.'
  - md:   '[EXPANDED] Was C8 "Short-Term Programs". Added 夏令营 and 学期交换 scope. These are X2 visa pathway programs — directly relevant to Thai pipeline. > src: 02-Row29'

## row 30 C12 -> `field-026-c12.md`

- **Notes**
  - xlsx: '[RENUMBERED] Was C9.'
  - md:   '[RENUMBERED] Was C9. > src: 02-Row30'

## row 32 C14 -> `field-027-c14.md`

- **Notes**
  - xlsx: '[RENUMBERED] Was C11.'
  - md:   '[RENUMBERED] Was C11. > src: 02-Row32'

## row 34 D1 -> `field-029-d1.md`

- **Notes**
  - xlsx: 'Flag Fortune 500 / well-known companies'
  - md:   'Flag Fortune 500 / well-known companies > src: 02-Row34'

## row 35 D2 -> `field-030-d2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row35'

## row 36 D7 -> `field-031-d7.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row36'

## row 37 D8 -> `field-032-d8.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row37'

## row 38 D9 -> `field-033-d9.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row38'

## row 39 D10 -> `field-034-d10.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row39'

## row 41 E1 -> `field-035-e1.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row41'

## row 42 E2 -> `field-036-e2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row42'

## row 43 E3 -> `field-037-e3.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row43'

## row 44 E4 -> `field-038-e4.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row44'

## row 45 E5 -> `field-039-e5.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row45'

## row 46 E6 -> `field-040-e6.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row46'

## row 47 E7 -> `field-041-e7.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row47'

## row 48 E8 -> `field-042-e8.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row48'

## row 49 E9 -> `field-043-e9.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row49'

## row 50 E10 -> `field-044-e10.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row50'

## row 51 E12 -> `field-045-e12.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row51'

## row 52 E13 -> `field-046-e13.md`

- **Notes**
  - xlsx: 'NEW. Top-3 question from intl students. Chinese law allows with school approval, varies by college.'
  - md:   'NEW. Top-3 question from intl students. Chinese law allows with school approval, varies by college. > src: 02-Row52'

## row 56 F1 -> `field-047-f1.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row56'

## row 57 F2 -> `field-048-f2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row57'

## row 58 F3 -> `field-049-f3.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row58'

## row 59 F4 -> `field-050-f4.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row59'

## row 60 F5 -> `field-051-f5.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row60'

## row 61 F6 -> `field-052-f6.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row61'

## row 62 F7 -> `field-053-f7.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row62'

## row 63 F8 -> `field-054-f8.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row63'

## row 65 G1 -> `field-055-g1.md`

- **Notes**
  - xlsx: 'Source: MOE DB. Do NOT send to LLM.'
  - md:   'Source: MOE DB. Do NOT send to LLM. > src: 02-Row65'

## row 66 G2 -> `field-056-g2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row66'

## row 67 G3 -> `field-057-g3.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row67'

## row 68 G4 -> `field-058-g4.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row68'

## row 69 G5 -> `field-059-g5.md`

- **Notes**
  - xlsx: 'Use Baidu Maps API. LLMs hallucinate coordinates.'
  - md:   'Use Baidu Maps API. LLMs hallucinate coordinates. > src: 02-Row69'

## row 70 G8 -> `field-060-g8.md`

- **Notes**
  - xlsx: 'Static lookup table. 100% deterministic.'
  - md:   'Static lookup table. 100% deterministic. > src: 02-Row70'

## row 71 G9 -> `field-061-g9.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row71'

## row 72 G10 -> `field-062-g10.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row72'

## row 73 G11 -> `field-063-g11.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row73'

## row 74 G12 -> `field-064-g12.md`

- **Notes**
  - xlsx: 'Static data per city. Tier changed 3→2.'
  - md:   'Static data per city. Tier changed 3→2. > src: 02-Row74'

## row 75 G13 -> `field-065-g13.md`

- **Notes**
  - xlsx: 'Database lookup. More reliable than LLM.'
  - md:   'Database lookup. More reliable than LLM. > src: 02-Row75'

## row 76 G14 -> `field-066-g14.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row76'

## row 78 H1 -> `field-067-h1.md`

- **Notes**
  - xlsx: 'Critical for Muslim students'
  - md:   'Critical for Muslim students > src: 02-Row78'

## row 79 H2 -> `field-068-h2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row79'

## row 80 H3 -> `field-069-h3.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row80'

## row 81 H4 -> `field-070-h4.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row81'

## row 82 H5 -> `field-071-h5.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row82'

## row 83 H6 -> `field-072-h6.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row83'

## row 84 H8 -> `field-073-h8.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row84'

## row 86 I1 -> `field-074-i1.md`

- **Notes**
  - xlsx: '⚠️ Changes yearly. Cross-ref quality report.'
  - md:   '⚠️ Changes yearly. Cross-ref quality report. > src: 02-Row86'

## row 87 I2 -> `field-075-i2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row87'

## row 88 I3 -> `field-076-i3.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row88'

## row 89 I4 -> `field-077-i4.md`

- **Notes**
  - xlsx: 'Pure arithmetic. Do NOT send to LLM.'
  - md:   'Pure arithmetic. Do NOT send to LLM. > src: 02-Row89'

## row 90 I5 -> `field-078-i5.md`

- **Notes**
  - xlsx: 'Key vocational quality metric'
  - md:   'Key vocational quality metric > src: 02-Row90'

## row 91 I6 -> `field-079-i6.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row91'

## row 92 I7 -> `field-080-i7.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row92'

## row 93 I8 -> `field-081-i8.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row93'

## row 95 K1 -> `field-082-k1.md`

- **Notes**
  - xlsx: '⚠️ Data freshness + self-reported'
  - md:   '⚠️ Data freshness + self-reported > src: 02-Row95'

## row 96 K2 -> `field-083-k2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row96'

## row 97 K12 -> `field-084-k12.md`

- **Notes**
  - xlsx: 'NEW. #1 ROI question for vocational students.'
  - md:   'NEW. #1 ROI question for vocational students. > src: 02-Row97'

## row 99 K10 -> `field-085-k10.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row99'

## row 100 K11 -> `field-086-k11.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row100'

## row 103 L2 -> `field-087-l2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row103'

## row 104 L3 -> `field-088-l3.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row104'

## row 107 L6 -> `field-089-l6.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row107'

## row 109 M1 -> `field-099-m1.md`

- **Notes**
  - xlsx: 'Validate format'
  - md:   'Validate format > src: 02-Row109'

## row 110 M2 -> `field-100-m2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row110'

## row 111 M3 -> `field-101-m3.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row111'

## row 112 M4 -> `field-102-m4.md`

- **Notes**
  - xlsx: 'Use social media API. LLMs hallucinate handles.'
  - md:   'Use social media API. LLMs hallucinate handles. > src: 02-Row112'

## row 113 M5 -> `field-103-m5.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row113'

## row 114 M6 -> `field-104-m6.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row114'

## row 116 N1 -> `field-105-n1.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row116'

## row 117 N2 -> `field-106-n2.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row117'

## row 118 N3 -> `field-107-n3.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row118'

## row 119 N4 -> `field-108-n4.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row119'

## row 120 N5 -> `field-109-n5.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row120'

## row 121 C15 -> `field-028-c15.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row121'

## row 122 J6 -> `field-093-j6.md`

- **Notes**
  - xlsx: None
  - md:   '— > src: 02-Row122'
