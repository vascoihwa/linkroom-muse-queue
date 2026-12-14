# 거절 코드 대응

규칙 원본은 서버 큐 응답의 `common_rules`와 일마다의 `instructions`예요. 이 문서는 거절됐을 때 어떻게 고치는지만 적어요.

거절된 일은 다음 회차에 `previous_rejections`와 함께 다시 와요. 로컬 기록 파일은 만들지 않아요.

## 모든 종류 공통

### result_schema
결과 모양이 `result_format`과 달라요. 칸 이름, 타입(글자/숫자/배열), 배열 길이를 `result_format`과 다시 맞춰요. JSON 밖에 설명을 붙이지 않아요.

### result_too_long
길이 상한을 넘었어요. 내용을 줄여서 다시 보내요. 상한은 그 일의 `instructions`에 있어요.

### result_url
입력에 없는 URL·도메인을 썼어요. 그 부분을 지워요. 링크는 서버가 붙여요.

### result_numbers
입력에 없는 숫자를 썼어요. `detail`에 걸린 숫자가 나와요.
- 숫자는 입력에 적힌 모양 그대로 옮겨요(`$1.64M` → `$1.64M`, `193,000` → `193,000`).
- 계산(합계·차이·비율)하거나 단위를 바꾸지 않아요.
- 개수를 세어 쓰지 않아요("세 건" 대신 내용만).
- 숫자를 피하려고 뜻을 바꾸지는 않아요.

### result_language
한국어가 너무 적어요. 고유명사·티커는 그대로 두고, 나머지 설명은 한국어로 써요.

## 종류별

### selftest_echo (selftest)
`echo` 칸이 입력의 `nonce`와 글자 하나까지 같아야 해요.

### selftest_forced_reject (selftest)
시험용으로 서버가 첫 시도를 일부러 거절한 거예요. 다음 회차에 같은 일을 정상으로 다시 보내면 받아져요.

### 그 밖의 종류
새 일 종류가 붙으면 그 종류의 코드가 여기에 더해져요. 여기에 없는 코드가 오면 `detail`과 그 일의 `instructions`를 보고 고쳐요.

## 무시(ignored) 코드

거절이 아니에요. 다시 보내지 않아요.
- `already_done` — 이미 받아진 일(같은 결과를 두 번 보낸 경우)
- `job_expired` — 기한이 지난 일
- `job_cancelled` — 사용자가 취소한 일
- `unknown_job` — 없는 일 ID
