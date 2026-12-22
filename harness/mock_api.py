# r315: a mock of the Messages API on the loopback, so the PINNED client can be driven with no model, no credential and no spend.
# usage: mock.py <port-file> <script.json> <log.jsonl>
#   script.json = a list of steps; step k is the Bash command (a string) the "model" asks for once k tool results are in the conversation,
#   or {"tool": NAME, "input": {...}}. After the last one it answers "done" and ends the turn. A request with no tools gets "ok".
import http.server, json, sys, threading

port_file, script, log = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
lock = threading.Lock()


def note(**k):
    with lock, open(log, "a") as f:
        f.write(json.dumps(k) + "\n")


def results(body):
    n = 0
    for m in body.get("messages", []):
        c = m.get("content")
        if isinstance(c, list):
            for b in c:
                if b.get("type") == "tool_result":
                    n += 1
    return n


def last_result(body):
    for m in reversed(body.get("messages", [])):
        c = m.get("content")
        if isinstance(c, list):
            for b in c:
                if b.get("type") == "tool_result":
                    return {"is_error": b.get("is_error"), "content": json.dumps(b.get("content"))[:600]}
    return None


class H(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def plain(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code); self.send_header("content-type", "application/json"); self.send_header("content-length", str(len(b)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(b)

    def do_HEAD(self): self.plain(200, {})

    def do_GET(self):
        note(get=self.path); self.plain(404, {"type": "error", "error": {"type": "not_found_error", "message": "mock"}})

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("content-length") or 0))
        try: body = json.loads(raw)
        except Exception: body = {}
        if "/v1/messages" not in self.path or "count_tokens" in self.path:
            note(post=self.path); self.plain(200, {"input_tokens": 10}); return
        tools = [t.get("name") for t in body.get("tools", [])]
        k = results(body)
        step = script[k] if tools and "Bash" in tools and k < len(script) else None
        if isinstance(step, str): step = {"tool": "Bash", "input": {"command": step, "description": "step %d" % k}}
        note(messages=len(body.get("messages", [])), tools=len(tools), results=k, step=step, last=last_result(body), model=body.get("model"), stream=body.get("stream"))
        msg = {"id": "msg_mock_%d" % k, "type": "message", "role": "assistant", "model": body.get("model"), "content": [],
               "stop_reason": None, "stop_sequence": None, "usage": {"input_tokens": 10, "output_tokens": 1}}
        if step:
            block = {"type": "tool_use", "id": "toolu_mock_%04d" % k, "name": step["tool"], "input": step["input"]}; stop = "tool_use"
        else:
            block = {"type": "text", "text": "done" if tools else "ok"}; stop = "end_turn"
        if not body.get("stream"):
            msg["content"] = [block]; msg["stop_reason"] = stop; self.plain(200, msg); return
        ev = [("message_start", {"type": "message_start", "message": msg})]
        if step:
            ev += [("content_block_start", {"type": "content_block_start", "index": 0, "content_block": dict(block, input={})}),
                   ("content_block_delta", {"type": "content_block_delta", "index": 0,
                                            "delta": {"type": "input_json_delta", "partial_json": json.dumps(step["input"])}})]
        else:
            ev += [("content_block_start", {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}}),
                   ("content_block_delta", {"type": "content_block_delta", "index": 0, "delta": {"type": "text_delta", "text": block["text"]}})]
        ev += [("content_block_stop", {"type": "content_block_stop", "index": 0}),
               ("message_delta", {"type": "message_delta", "delta": {"stop_reason": stop, "stop_sequence": None}, "usage": {"output_tokens": 5}}),
               ("message_stop", {"type": "message_stop"})]
        out = "".join("event: %s\ndata: %s\n\n" % (e, json.dumps(d)) for e, d in ev).encode()
        self.send_response(200); self.send_header("content-type", "text/event-stream"); self.send_header("content-length", str(len(out)))
        self.end_headers(); self.wfile.write(out)


s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
open(port_file, "w").write(str(s.server_address[1]))
s.serve_forever()
