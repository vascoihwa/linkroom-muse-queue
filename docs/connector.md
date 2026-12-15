# 커넥터 연결

Linkroom 범용 작업 큐 API는 미니PC `g3s`에서 돌아가고, Tailscale 네트워크 안에서만 닿아요. Funnel은 켜지 않아요.

번역 커넥터(`custom.linkroom-muse`)와는 **다른 커넥터**예요. 토큰도 달라요. 번역 커넥터를 고치거나 지우지 마세요.

## 토큰

토큰은 이 문서에도, 코드에도, 채팅에도 적지 않아요. 새 환경에서 직접 입력해요.

아래 정보로 보안 연결을 만들고, 토큰(`lmq_`로 시작)은 그 화면에서 직접 입력하세요.

```json
{
  "provider": "linkroom-muse-queue",
  "auth_scheme": "api_key",
  "placement": "bearer_header",
  "api_hosts": ["g3s.tail90538e.ts.net"]
}
```

## 연결 확인

```text
python3 linkroom_muse_queue.py queue
```

- 처음 부를 때 승인 카드가 뜰 수 있어요. 직접 승인해 주세요. 처음 결과를 보낼 때도 한 번 뜰 수 있어요. 2026-12-14 설치 때는 보안 연결 뒤 한 번도 뜨지 않았어요(새 채팅·앱 재시작·간격 변경 포함).
- 응답에는 `protocol`(`muse-queue-v1`), `round_id`, `common_rules`, `jobs`가 들어 있어요. `jobs`가 비어 있으면 할 일이 없는 거예요.
- `queue` 명령은 `X-Linkroom-Wait: 25` 헤더를 붙여요(롱 폴링, 서버 0.79.0부터). 주소는 그대로고 쿼리 문자열은 없어요.
- 상태만 볼 때는 `python3 linkroom_muse_queue.py peek`를 써요. `X-Linkroom-Peek: 1` 헤더로 일을 가져가지 않고 대기·진행 숫자만 돌려주며, 요청 기록도 남기지 않아요.

## 결과 보내기

```text
python3 linkroom_muse_queue.py results /tmp/muse_queue_<round>.json
```

```json
{"protocol":"muse-queue-v1","round_id":"…","model":"…","results":[{"job_id":"…","result":{…}}]}
```

응답의 `accepted`·`rejected`·`ignored` 대응은 `docs/rejections.md`를 보세요.

## 오류가 나면

- 401이 나오면 먼저 도우미가 이 커넥터(`custom.linkroom-muse-queue`)의 자격을 붙였는지 봐요. 서버에서 큐를 꺼 둔 경우에도 401이에요.
- 자격을 붙인 요청도 계속 401이면, 사용자에게 새 토큰을 받아 다시 연결해요.
- 시간 초과 뒤에는 같은 결과 파일을 한 번 더 보내도 안전해요. 서버가 일마다 한 번만 받아요.

## 서버 쪽 안내

[vascoihwa/linkroom](https://github.com/vascoihwa/linkroom)의 `selfhost/docs/muse-queue/`를 보세요.
