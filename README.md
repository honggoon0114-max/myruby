# myruby

청약홈 청약캘린더의 분양·무순위 공고를 바탕으로 20~30초 세로 영상을 만드는 코드입니다.
다른 주제도 나중에 붙일 수 있게 주제 모듈을 분리했습니다.

## 원칙
- 저작권 문제가 없는 무료 사진·영상만 사용합니다. (Pexels, Pixabay, Wikimedia Commons 등 라이선스 확인된 자료)
- 모든 소재는 출처와 라이선스를 `data/media_licenses.json`에 기록합니다.
- 핵심만 뽑아 20~30초, 세로 1080x1920, 큰 자막 + 내레이션 형식입니다.
- 숫자와 날짜는 공고 원문으로 검증하고, 확인 안 된 내용은 넣지 않습니다.
- 내용과 관련 없는 무료 자료를 억지로 쓰지 않습니다. 관련 소재가 없으면 지도·그래픽·자막으로 대체합니다.

## 구조
- `src/sources/` 공고 수집 (청약홈 등)
- `src/media/` 무료 소재 검색·다운로드·라이선스 기록
- `src/script/` 핵심 추출과 자막/내레이션 대본 생성
- `src/render/` 영상 렌더링 (ffmpeg)
- `src/topics/` 주제별 모듈 (cheongyak, 이후 확장)
- `data/` 공고·소재 기록
- `output/` 완성 영상

## 실행
```bash
python3 -m src.main --topic cheongyak --dry-run
```
