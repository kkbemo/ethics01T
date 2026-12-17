# 학생별 생활기록부 점검·평가 에이전트

Claude Code에서 이 저장소를 열고 `/saenggibu-check` 를 실행하거나 "예시학생 생기부 점검해줘"라고 요청하면 됩니다.

## 구성

| 파일 | 역할 |
|---|---|
| `.claude/skills/saenggibu-check/SKILL.md` | 오케스트레이터: 어떤 서브에이전트를 어떤 순서로 부를지 결정 |
| `.claude/agents/ipsa-prompt-writer.md` | **(A-1)** 학생 맥락에 맞춰 입학사정관 프롬프트를 **매번 새로** 작성 (생기부는 읽지 않음) |
| `.claude/agents/ipsa-evaluator.md` | **(A-2)** 새로 받은 프롬프트의 관점으로 생기부 전체 분석 |
| `.claude/agents/suhaeng-analyzer.md` | **(B-1)** 수행평가 결과물 → 관찰 증거(E1, E2…) 추출 |
| `.claude/agents/curriculum-mapper.md` | **(B-2)** 증거 → 성취기준·성취수준(A~E)·교과역량 매핑 |
| `.claude/agents/record-auditor.md` | **(B-3)** 종합해서 세특 점검(근거·교육과정 연계·기재요령·바이트) + 수정안 |
| `references/기재요령_체크리스트.md` | 기재 금지·주의 사항(당해 연도 기준으로 갱신 필요) |
| `scripts/neis_bytes.py` | NEIS 바이트 계산기 |

```
(A) ipsa-prompt-writer ─(새 프롬프트)─▶ ipsa-evaluator
(B) suhaeng-analyzer ─▶ curriculum-mapper ─▶ record-auditor
```

## 사용 준비
1. `students/_예시학생/` 을 복사해 `students/<가명ID>/` 를 만들고 `profile.md`, `생기부.*`, `수행평가/` 를 채웁니다.
2. `curriculum/<교과>/` 에 성취기준·성취수준·교과역량·평가계획 원문을 넣습니다. (없으면 결과에 `[출처 미확인]` 표시가 붙습니다)
3. `curriculum/기재요령/` 에 올해 기재요령 발췌를 넣으면 체크리스트보다 우선 적용됩니다.

## 요청 예시
- "S01 입학사정관 관점으로 평가해줘" → A
- "S01 입학사정관 3가지 관점으로 비교해줘" → A를 페르소나 바꿔 3회
- "S01 윤리와 사상 칸트 논술 수행평가 보고 세특 점검해줘" → B
- "S01 전부 점검" → B 후 A

결과는 `reports/<학생>/` 에 날짜별 md 파일로 저장됩니다.

## 개인정보
`students/` 와 `reports/` 는 `.gitignore` 로 커밋되지 않습니다(예시 폴더 제외). 실명 대신 가명 ID를 쓰세요. 평가·수정안은 참고 자료이며 최종 기재 판단은 교사에게 있습니다.
