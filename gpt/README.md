# laighthouse-plugin-external — ChatGPT / Codex판

레포 루트의 Claude Code 플러그인(`skills/`, `hooks/`)을 **ChatGPT / Codex 플러그인**으로 옮긴 것입니다.
스킬 본문·스크립트의 단일 소스는 Claude판(`skills/`·`shared/`·`hooks/`)이며, `gpt/skills/`와 `gpt/hooks/*.py`는
`sync_from_claude.py`가 만드는 사본입니다 — **직접 고치지 말고** Claude판을 고친 뒤 다시 실행하세요.

```bash
python gpt/sync_from_claude.py
```

> **스킬 폴더는 자기완결이다(Claude판도 같다).** Claude 데스크톱 Cowork는 스킬 폴더 하나만 올리고, 웹 Chat은 스킬 zip 하나만 받는다.
> 그래서 스킬마다 필요한 공용 파일(`shared/`)과 `overall-summary`의 스크립트·문서를 `scripts/bundle_skills.py`가 스킬 폴더 안으로 복사한다.
> 원본은 레포 루트 `shared/`와 `skills/overall-summary/`다 — 사본(`skills/<스킬>/shared/`, `overall-summary-*`의 `assets/`·`references/`)은
> 고치지 말고, 원본을 고친 뒤 `python3 scripts/bundle_skills.py`(또는 위 sync — 먼저 번들을 맞춘다)를 실행한다.
> 그중 레포 루트 `common.json`에 적힌 경로(훅, external_context, overall-summary와 그 킷 등)는 laighthouse-plugin-common 레포의
> 사본이므로 공통 레포에서 고치고 `python3 ../laighthouse-plugin-common/sync.py`로 가져온다(`scripts/bundle_skills.py` docstring 참고). 스킬 문서와 스크립트는
> 스킬 폴더 밖(`../`)을 가리키지 않는다. `python3 scripts/bundle_skills.py --check`와 `tests/test_cowork_isolation.py`가 이를 검사한다.

## 배포 형태

| 배포 형태 | 대상 | 훅 |
|---|---|---|
| **플러그인** (`gpt/.codex-plugin/plugin.json` + `.mcp.json` + `assets/`(아이콘, laighthouse-plugin-common 사본) + `hooks/` + `skills/`) | ChatGPT 데스크톱 Work 모드, Codex — 레포 루트 `.agents/plugins/marketplace.json`(로컬 마켓플레이스)로 설치 | 응답 저장 훅 동작(`/hooks`에서 신뢰 필요) |
| **스킬 zip** (`build_skill_zips.ps1` 산출물) | chatgpt.com 웹 Chat — 스킬 하나씩 업로드, MCP는 설정에서 커넥터로 연결 | 없음 — 모델이 받은 응답을 직접 파일로 저장 |

## Claude판과 다른 점

| | Claude Code (레포 루트) | ChatGPT / Codex (`gpt/`) |
|---|---|---|
| 매니페스트 | `.claude-plugin/plugin.json` | `gpt/.codex-plugin/plugin.json` + 스킬별 `agents/openai.yaml`(원본은 `gpt/agents-meta/`) |
| MCP | `.mcp.json` (`"type": "http"`) | `gpt/.mcp.json` (`"type": "streamable-http"`) |
| 훅 | `hooks/hooks.json` (`${CLAUDE_PLUGIN_ROOT}`) | `gpt/hooks/hooks.json` (`${PLUGIN_ROOT}`, 접미 매칭 matcher) — 스크립트(`save_responses.py`·`capture_*.py`·`ad_performance_domain.py`)는 같은 파일. SessionStart(compact) 등록은 Claude판에만 있어 GPT판은 압축 뒤 도메인 규칙을 다시 넣지 않는다 |
| SKILL.md | 원본 | 첫 제목 아래 ChatGPT/Codex 환경 안내 추가(스킬 계열별 — 훅이 없는 웹 Chat에서의 응답 저장 방법), 평가 주체 "Claude의 평가"를 "ChatGPT의 평가"로 바꾼다 |

## 설치 A — 플러그인 (ChatGPT 데스크톱 Work 모드 / Codex)

1. 이 레포를 클론합니다. 레포 루트의 `.agents/plugins/marketplace.json`이 `gpt/`를 플러그인으로 가리킵니다.
   레포 밖에서 쓰려면 `codex plugin marketplace add <레포 루트 경로>`.
2. Plugins Directory에서 소스 "Laighthouse External"을 선택해 **Laighthouse Report**를 설치합니다(MCP 인증은 설치 시).
   스킬: `daily-report`·`mtd-report`·`monthly-report`, `overall-summary`(+ `-comment`·`-total`·`-tables`·`-history`·`-mix`),
   `naver-search`·`naver-news`·`naver-blog`·`weather-impact`, `naver-ads-guide`, `nextmonth-budget-planning`, `midmonth-budget-adjustment`, `media-mix-backtest-check`, `campaign-budget-direction`, `mix-upload`, `app-guide`.
3. 대화에서 `/hooks`를 열어 `save_responses.py`·`capture_ad_performance.py`·`capture_change_raw.py`·`ad_performance_domain.py`(get_ad_performance 응답에 광고 성과 도메인 규칙 주입)를 신뢰합니다. 신뢰하지 않아도 스킬은 동작하지만, 모델이 응답을
   직접 파일로 저장해야 해서 느리고 큰 응답 섹션은 빠질 수 있습니다. 실행 환경에 `python3`가 필요합니다.
   `media-mix-backtest-check`·`campaign-budget-direction`·`midmonth-budget-adjustment`는 저장 훅이 남긴 응답만 읽으므로 훅을 신뢰해야 동작합니다(웹 Chat zip은 만들지 않습니다).

## 설치 B — 스킬 zip (chatgpt.com 웹 Chat)

```powershell
.\gpt\build_skill_zips.ps1
```

`~/Downloads/laighthouse-external-gpt-skills/<스킬>.zip`이 생성됩니다(sync를 먼저 자동 실행하고, 만든 zip을 다시 열어
OpenAI Skills 규격과 SKILL.md가 참조하는 `references/`·`assets/` 파일이 번들에 있는지 검사합니다). Sidebar → Plugins →
Skills → Create → Upload from your computer에서 하나씩 올리고, `laighthouse` MCP 서버를 커넥터로 연결합니다.
