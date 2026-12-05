# board/ — 编队黑板目录

按 DH-10 第十节（事件流）与 DH-47（gh-aw 试点落仓同批建）建立，2026-12-05 由 Kobayashi 落仓。

用途：全编队共享黑板。事件流 events.jsonl 等文件由各归口按 DH-10 规格只追加写入（字段 seq, ts, agent, type, task, artifact_path, sha256, confidence, ttl_until, dh_ref）；全局 seq 的分配口径以主 Muse 定版为准，本目录建立不预置任何事件记录。
