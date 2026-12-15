# Linkroom Muse 작업 큐

> **2026-12-16 옮김 — 이 저장소는 더 고치지 않아요.** 내용은 커밋 기록째 [`vascoihwa/muse-lab`](https://github.com/vascoihwa/muse-lab)의 `linkroom/queue/` 폴더로 옮겼어요(비공개). 새 수정은 거기에 올려요. 설치된 스킬 폴더 이름(`linkroom-muse-queue`)과 커넥터 이름(`custom.linkroom-muse-queue`)은 그대로예요. Muse가 옮겨 간 것을 확인하면 이 저장소는 보관(읽기 전용)으로 바꿔요.

이 구성의 이름은 Muse 범용 작업 큐이고, 쓰인 방식은 에이전트 릴레이([vascoihwa/toolkit](https://github.com/vascoihwa/toolkit)의 `patterns/agent-relay.md`)예요.

Linkroom 서버가 Muse에게 여러 종류의 일을 맡기고(지금은 시험용 `selftest`만, 실제 일 종류는 나중에 붙음), Muse가 정해진 간격마다 와서 일을 가져가 결과를 돌려주는 작업이에요. 일 종류마다의 규칙은 서버가 큐 응답(`instructions`)으로 주고, 이 저장소에는 일하는 순서와 거절 대응만 적어 두었어요.

투자 정보 번역(`vascoihwa/linkroom-translate-relay`)과는 따로예요. 커넥터·토큰·정기 작업이 모두 달라요.

## 이 저장소에 있는 것

- `skill/SKILL.md` — 일하는 순서와 거절 대응을 적은 스킬 설명서
- `skill/linkroom_muse_queue.py` — 큐를 가져오고 결과를 보내는 도우미 코드. 토큰은 없어요
- `docs/connector.md` — 커넥터 연결 방법. 토큰은 새 환경에서 직접 입력
- `docs/schedule.md` — 정기 작업(하나, 10분) 설명
- `docs/rejections.md` — 거절 코드별 대응

토큰, 비밀번호, Tailscale 비밀 정보는 이 저장소에 넣지 않아요.

## 새 Muse에서 스킬을 넣는 순서

1. 이 저장소를 받아요.
2. `skill/` 폴더를 `~/workspace/custom-skills/linkroom-muse-queue/`에 넣어요. `SKILL.md`와 `linkroom_muse_queue.py`가 같이 있어야 해요.
3. `docs/connector.md`대로 커넥터 `linkroom-muse-queue`를 새로 연결해요. 토큰은 사용자가 직접 입력해요.
4. Muse 기기가 Tailscale에서 미니PC에 닿는지 확인해요(번역과 같은 기기면 이미 됨).
5. 큐를 한 번 가져와서 연결을 확인해요.
6. `docs/schedule.md`대로 정기 작업 하나를 만들어요.

## 사람이 직접 해야 하는 것

- **토큰 입력**: 미니PC에서 발급한 `lmq_…` 토큰을 보안 연결에 직접 입력해요.
- **Tailscale 승인**: 새 Muse 기기일 때만.
- **처음 승인 카드**: 처음 큐를 가져올 때와 처음 결과를 보낼 때 한 번씩.

## 서버 쪽 안내

[vascoihwa/linkroom](https://github.com/vascoihwa/linkroom)의 `selfhost/docs/muse-queue/`(설계 `DESIGN.md`, 시험 순서 `TEST-PLAN.md`)를 보세요.
