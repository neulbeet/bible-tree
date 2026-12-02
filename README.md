# 안녕교회 성경 나무 키우기

안녕교회 교인들이 함께 쓰는 1년 성경 통독 앱이에요.

- 앱 주소: https://neulbeet.github.io/bible-tree/
- 기록은 각자의 휴대폰에 저장돼요. 폰을 바꿀 땐 [사용법] → 코드 만들기/넣기
- 글꼴: 갈무리(Galmuri), SIL Open Font License (Galmuri-OFL.md)

## 고치는 법 (개발용)
- 앱 원본은 `src/template.html` 이에요. 나무·동물 도트 그림은 `src/sprites.json`, 1년 본문 일정은 `src/quests.json`.
- 고친 뒤 저장소 맨 위에서 `python3 src/build.py` 를 실행하면 `index.html`(실제 앱)과 `sw.js`가 새로 만들어져요.
- `index.html`을 직접 고치지 말고 `src/template.html`을 고친 다음 build 하세요.
- 확인용 주소: `index.html?sim=50-30` (읽기 50번·묵상 30번 상태), `?today=2027-03-24` (그 날짜로 보기). 실제 기록과 따로 저장돼요.
