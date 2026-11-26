"""Serve a report with a project-provided inference adapter using Python 3.10+."""
import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer
import importlib.util
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    parser.add_argument('--adapter', type=Path, required=True)
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    report = args.report.resolve()
    spec = importlib.util.spec_from_file_location('project_adapter', args.adapter.resolve())
    adapter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(adapter)
    if not callable(getattr(adapter, 'infer', None)):
        parser.error('adapter must export infer(request)')

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path not in ('/', '/index.html'):
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(report.read_bytes())

        def do_POST(self):
            if self.path != '/api/infer':
                self.send_error(404)
                return
            try:
                length = int(self.headers.get('Content-Length', 0))
                if not 0 < length <= 40_000_000:
                    raise ValueError('图片请求超过大小限制')
                request = json.loads(self.rfile.read(length))
                if not isinstance(request, dict) or not isinstance(request.get('image'), str):
                    raise ValueError('请求须包含 image')
                result = adapter.infer(request)
                if not all(key in result for key in ('original', 'image', 'counts', 'seconds')):
                    raise ValueError('适配器缺少结果字段')
                self.respond(200, result)
            except (ValueError, KeyError, TypeError) as error:
                self.respond(400, {'error': str(error)})
            except Exception:
                import traceback
                traceback.print_exc()
                self.respond(500, {'error': '模型推理失败，请查看本地日志'})

        def respond(self, status, result):
            body = json.dumps(result, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(body)

    server = HTTPServer(('127.0.0.1', args.port), Handler)
    print(f'模型验证报告 http://127.0.0.1:{args.port}', flush=True)
    server.serve_forever()


if __name__ == '__main__':
    main()
