import json, sys

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from zetapy.stream import ChatAssembly, iter_sse_lines, parse_event

# 実キャプチャと同じ形の SSE を生成（JSON は json.dumps で正当性を保証）
def sse(obj) -> str:
    return "data:" + json.dumps(obj, ensure_ascii=False)

chunk1 = {"event": "IN_PROGRESS", "chunkMessage": {"contents": [
    {"type": "TEXT", "speakerName": "ナレーター", "position": "NARRATOR", "text": "*朝"}]}, "index": None}
chunk2 = {"event": "IN_PROGRESS", "chunkMessage": {"contents": [
    {"type": "TEXT", "speakerName": "ナレーター", "position": "NARRATOR", "text": "*朝靄がまだ庭園の芝を湿らせている。*"}]}, "index": None}
chunk3 = {"event": "IN_PROGRESS", "chunkMessage": {"contents": [
    {"type": "TEXT", "speakerName": "ナレーター", "position": "NARRATOR", "text": "*朝靄がまだ庭園の芝を湿らせている。*\n"},
    {"type": "TEXT", "speakerName": "ナノ", "position": "LEFT", "text": "おはよう"}]}, "index": None}
done = {"event": "CHAT_COMPLETE",
        "replyMessage": {"id": "M1", "contents": [
            {"type": "TEXT", "speakerName": "ナレーター", "position": "NARRATOR", "text": "*朝靄がまだ庭園の芝を湿らせている。*\n"},
            {"type": "TEXT", "speakerName": "ナノ", "position": "LEFT", "text": "おはよう"}]},
        "requestMessage": {"id": "M0"}}

lines = [sse(chunk1), sse(chunk2), sse(chunk3), sse(done), ""]
objs = list(iter_sse_lines(lines))
assert len(objs) == 4, len(objs)

asm = ChatAssembly()

# 1) CHAT_COMPLETE 前: IN_PROGRESS の chunkMessage は「累積」（追記ではない）
for obj in objs[:3]:
    ev = parse_event(obj)
    assert ev is not None and ev.kind == "IN_PROGRESS", obj
    asm.feed(ev)
assert asm.text == "*朝靄がまだ庭園の芝を湿らせている。*\nおはよう", asm.text
assert asm.chunks == 3 and not asm.finished

# 2) CHAT_COMPLETE: 確定メッセージで置き換わる
asm.feed(parse_event(objs[3]))
assert asm.finished and asm.reply_message["id"] == "M1"
assert asm.request_message["id"] == "M0"
assert asm.text == "*朝靄がまだ庭園の芝を湿らせている。*\nおはよう"
assert asm.speakers[0] == ("ナレーター", "*朝靄がまだ庭園の芝を湿らせている。*\n")
assert asm.speakers[1] == ("ナノ", "おはよう")
print("stream test OK (cumulative chunks -> CHAT_COMPLETE)")
