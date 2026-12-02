# B0 served clause

- subject_id: FHS-5_PLP/W1
- scope: W1-NF-01
- manifest_sha256: f00b4ee93611e738e409d40758aa320b0bfec3ef0a01fea04dbf5bcb9f1566dc
- work_order: W1-D2
- case_id: W1-API-01
- clause_id: 00_W1_PI_PD.md#6.3 Bridge 四 API 與 BodyResolver
- clause_text_sha256: a91a0674c780cd7c8e35c4a7a662f2e84a8475de994dfa9184fe32009a604c2e
- path: 00_W1_PI_PD.md
- line_start: 321
- line_end: 335
- producer: native_body_resolver
- producer_artifact_sha256: 35497e2b59f209625c6547a6f95afec60962ed3a6ea498290acee1d6ced494ff

## OPERATION EXPECTED

- api: inspect_package
- response_terms: children, NEG, Exception, missing, semantic_state
- failure_tokens: SEMANTICS_ORIGINAL_READER_UNBOUND

END OPERATION EXPECTED

## CLAUSE TEXT

| API | Request → Response | 失敗 |
|---|---|---|
| `inspect_package(manifest, root)` | 授權 root、manifest path、expected identity/sha → source_refs、requirements、effect_constraints、verification_refs、unresolved_refs、manifest digest | `SOURCE_INTEGRITY_FAILED`、`PACKAGE_INCOMPLETE_LOCAL`、`PATH_OUTSIDE_ROOT` |
| `explain_slice(view, *, kinds=None)` | view/kinds → clause_refs、parent、children（含 NEG/Exception）、missing、semantic_state | `SEMANTICS_ORIGINAL_READER_UNBOUND`、heading-only |
| `render_agent_context(explanation)` | explanation/target_host/scope → context_utf8、source_locators、untrusted_markers、context_sha256、missing | `CONTEXT_SCOPE_MISMATCH`、`UNTRUSTED_SOURCE_DATA` |
| `compare_context(before, after)` | 同 subject/scope 兩期 → comparable、added/removed/changed exact tuple、unknown | `COMPARE_CROSS_SUBJECT_DENY`、`DELTA_UNVERIFIED` |

BodyResolver：授權 root 先 canonicalize；拒 absolute、UNC、drive-relative、`..`、alias、symlink/junction/reparse 出界、duplicate JSON key、非法 UTF-8、NaN、schema/type/missing、SHA/span drift；讀前讀後核 identity 與 resolved path（TOCTOU）；size limit（8MB／256 files／100000 lines 候選，可 stream/snapshot 但不靜默截斷）；回 `source_local_id, raw_sha256, line_start/end, line_sha256, full_text, path_scope, reader_state`。原域 canonical 未取得時 `UNBOUND`，Generic 以真來源＋實質 Reviewer 獨立證，不假 OriginalReader ACK。

**Schema dispatch（D04）**：`inspect_package` 先讀 05 `schema=FHS5.PLP.W1.SourceManifest.NF@1`，direct 讀五 MD；舊 15 檔 parser 僅在 `manifest.schema` 為 legacy 時啟用，且輸出 `projection_of_sha256`。六檔直讀是主路，舊投影不是前置。

---

END CLAUSE TEXT
