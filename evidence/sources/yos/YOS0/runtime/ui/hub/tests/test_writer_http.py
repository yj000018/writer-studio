#!/usr/bin/env python3
"""HTTP tests for the isolated candidate. Never import the live server or runtime modules."""
import contextlib
import http.client
import http.server
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import threading
import types
import unittest
from unittest import mock
import urllib.request

HERE = Path(__file__).resolve().parent
CANDIDATE = (HERE.parent / 'server.py').resolve()
if not CANDIDATE.is_file():
    raise RuntimeError('versioned hub server missing')

# Stub imports before executing the actual copied module. In particular, its
# module-level sudo/config read is simulated; no secret or service is read.
router_module = types.ModuleType('secure_drop.router')
class FakeRouter:
    def handle(self, handler):
        return False
class FakeMixin:
    pass
router_module.SecureDropRouter = FakeRouter
router_module.SecureDropHandlerMixin = FakeMixin
package = types.ModuleType('secure_drop')
package.__path__ = []
ops = types.ModuleType('ops_client')
ops.load_client = lambda: (_ for _ in ()).throw(AssertionError('ops forbidden'))
ops.request = ops.load_client
sys.modules.update({'secure_drop': package, 'secure_drop.router': router_module, 'ops_client': ops})
loader = importlib.machinery.SourceFileLoader('review_server', str(CANDIDATE))
spec = importlib.util.spec_from_loader(loader.name, loader)
server_module = importlib.util.module_from_spec(spec)
with mock.patch.object(subprocess, 'check_output', return_value=b'{"api_key":""}') as module_check:
    loader.exec_module(server_module)
    assert module_check.call_count == 1

class WriterHTTPTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix='synthetic-', dir=HERE)
        cls.base = Path(cls.tmp.name)
        (cls.base / 'exports').mkdir()
        (cls.base / 'writer_status.json').write_text('{"ok":false,"stage":"synthetic"}', encoding='utf-8')
        (cls.base / 'state.json').write_text('{"phase":"review","chapters_drafted":2}', encoding='utf-8')
        (cls.base / 'seed.txt').write_text('Synthetic seed', encoding='utf-8')
        (cls.base / 'seeds.txt').write_text('TITLE: Synthetic\n' + 'Synthetic description. ' * 8, encoding='utf-8')
        (cls.base / 'run.log').write_text('synthetic log', encoding='utf-8')
        (cls.base / 'exports' / 'manuscrit.md').write_text('synthetic manuscript', encoding='utf-8')
        (cls.base / 'index.html').write_text('synthetic static page', encoding='utf-8')
        server_module.AN_DIR = str(cls.base)
        server_module.RUN_LOG = str(cls.base / 'run.log')
        server_module.STATE = str(cls.base / 'state.json')
        server_module.SEEDS = str(cls.base / 'seeds.txt')
        server_module.SEED_CUR = str(cls.base / 'seed.txt')
        # Keep the real dispatch and route implementations but redirect static files.
        class TestHandler(server_module.H):
            def __init__(self, *args, **kwargs):
                http.server.SimpleHTTPRequestHandler.__init__(self, *args, directory=str(cls.base), **kwargs)
            def log_message(self, format, *args):
                pass
        cls.httpd = server_module.S(('127.0.0.1', 0), TestHandler)
        cls.port = cls.httpd.server_address[1]
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()  # Stops only the private in-process test server; no OS signal.
        cls.httpd.server_close()
        cls.thread.join()
        cls.tmp.cleanup()

    def setUp(self):
        self.stack = contextlib.ExitStack()
        self.addCleanup(self.stack.close)
        self.blocked = {}
        for obj, name in ((subprocess, 'Popen'), (subprocess, 'run'),
                          (subprocess, 'call'), (subprocess, 'check_call'),
                          (os, 'system'), (os, 'kill'), (urllib.request, 'urlopen')):
            self.blocked[name] = self.stack.enter_context(mock.patch.object(
                obj, name, side_effect=AssertionError(name + ' forbidden')))
        self.check = self.stack.enter_context(mock.patch.object(
            subprocess, 'check_output', side_effect=AssertionError('check_output forbidden')))
        real_connect = socket.socket.connect
        port = self.port
        def local_only(sock, address):
            if address != ('127.0.0.1', port):
                raise AssertionError('network forbidden: ' + repr(address))
            return real_connect(sock, address)
        self.stack.enter_context(mock.patch.object(socket.socket, 'connect', new=local_only))

    def request(self, method, path, body=None):
        conn = http.client.HTTPConnection('127.0.0.1', self.port, timeout=3)
        try:
            conn.request(method, path, body=body, headers={'Content-Type': 'application/json'})
            response = conn.getresponse()
            return response.status, response.getheader('Content-Type', ''), response.read()
        finally:
            conn.close()

    def assert_refused(self, method, path, body=None):
        status, content_type, data = self.request(method, path, body)
        self.assertEqual(status, 503, (method, path, data))
        self.assertTrue(content_type.startswith('application/json'))
        self.assertEqual(json.loads(data), {'ok': False, 'error': 'writer_generation_disabled'})
        self.check.assert_not_called()
        for m in self.blocked.values():
            m.assert_not_called()

    def allow_fake_ps(self):
        def fake_check(args, **kwargs):
            self.assertEqual(args, ['ps', '-eo', 'pid,cmd'])
            return b'PID CMD\n'
        self.check.side_effect = fake_check

    def test_writer_new_theme_all_inputs_fail_closed(self):
        for path, body in [('/api/writer-new-theme', '{"theme":"synthetic"}'),
                           ('/api/writer-new-theme', '{}'),
                           ('/api/writer-new-theme', '{not-json'),
                           ('/api/writer-new-theme?x=1', ''),
                           ('/api/writer-new-theme-extra', '{"theme":"x"}')]:
            with self.subTest(path=path, body=body):
                self.assert_refused('POST', path, body)

    def test_autonovel_generate_all_inputs_fail_closed(self):
        for path in ['/api-autonovel/generate', '/api-autonovel/generate?n=1',
                     '/api-autonovel/generate?n=0', '/api-autonovel/generate?n=bad',
                     '/api-autonovel/generate?n=1%3Bwhoami', '/api-autonovel/generate-extra']:
            with self.subTest(path=path):
                self.assert_refused('POST', path, '{bad')

    def test_run_start_every_phase_before_ps(self):
        queries = [f'action=start&phase={phase}' for phase in
                   ('foundation', 'drafting', 'revision', 'export', 'full', 'invalid')]
        queries += ['action=%73tart', 'action=status&action=start', 'action=start&action=',
                    'x=1&action=start&cycles=20']
        for query in queries:
            with self.subTest(query=query):
                self.assert_refused('GET', '/api-autonovel/run?' + query)
        self.assert_refused('GET', '/api-autonovel/run-extra?action=start')

    def test_read_run_actions_and_select_are_preserved(self):
        self.allow_fake_ps()
        status, content_type, body = self.request('GET', '/api-autonovel/run')
        self.assertEqual(status, 200)
        obj = json.loads(body)
        self.assertEqual(obj['state']['phase'], 'review')
        self.assertFalse(obj['running'])
        self.assertTrue(obj['has_seed'])
        self.assertIn('synthetic log', obj['log'])
        status, _, body = self.request('GET', '/api-autonovel/run?action=status&action=logs')
        self.assertEqual((status, body), (200, b'synthetic log'))
        status, _, body = self.request('GET', '/api-autonovel/run?action=list')
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)['concepts'][0]['title'], 'Synthetic')
        status, _, body = self.request('GET', '/api-autonovel/run?action=select&i=0')
        self.assertEqual(json.loads(body), {'ok': True, 'selected': 0})
        self.assertIn('Synthetic description', (self.base / 'seed.txt').read_text())
        status, _, body = self.request('GET', '/api-autonovel/run?action=outputs')
        self.assertEqual(status, 200)
        self.assertIn('manuscrit.md', [x['name'] for x in json.loads(body)['outputs']])
        self.assertEqual(self.request('GET', '/api-autonovel/run?action=unknown')[0], 400)
        self.assertEqual(self.check.call_count, 6)
        for m in self.blocked.values(): m.assert_not_called()

    def test_stop_rejected_without_ps_or_signal(self):
        for query in ('action=stop', 'action=%73top', 'action=status&action=stop'):
            status, content_type, body = self.request('GET', '/api-autonovel/run?' + query)
            self.assertEqual(status, 409)
            self.assertTrue(content_type.startswith('application/json'))
            self.assertEqual(json.loads(body), {'ok': False, 'error': 'writer_stop_disabled_during_quarantine'})
        self.check.assert_not_called()
        for m in self.blocked.values(): m.assert_not_called()

    def test_writer_status_seeds_exports_and_static(self):
        status, _, body = self.request('GET', '/api/writer-status')
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {'ok': False, 'stage': 'synthetic'})
        status, _, body = self.request('GET', '/api-autonovel/seeds')
        self.assertEqual(status, 200)
        self.assertIn(b'Synthetic description', body)
        for path in ['/autonovel-exports/manuscrit.md', '/writer-exports/manuscrit.md']:
            status, _, body = self.request('GET', path)
            self.assertEqual((status, body), (200, b'synthetic manuscript'))
        self.assertEqual(self.request('GET', '/index.html')[2], b'synthetic static page')
        self.check.assert_not_called()
        for m in self.blocked.values(): m.assert_not_called()

    def test_missing_status_does_not_invent_chapters_or_words(self):
        status_file = self.base / 'writer_status.json'
        saved = status_file.read_bytes()
        status_file.unlink()
        try:
            status, _, body = self.request('GET', '/api/writer-status')
            obj = json.loads(body)
            self.assertEqual(status, 200)
            self.assertEqual((obj['ok'], obj['stage'], obj['words'], obj['chapter_count']), (False, 'unknown', None, None))
            self.assertEqual(obj['error'], 'writer_status_unavailable')
            self.assertEqual(obj['export_urls'], [])
        finally:
            status_file.write_bytes(saved)
        self.check.assert_not_called()
        for m in self.blocked.values(): m.assert_not_called()

    def test_wrong_methods_do_not_reach_generation(self):
        for method, path in [('POST', '/api-autonovel/run?action=start'),
                             ('GET', '/api-autonovel/generate?n=1'),
                             ('GET', '/api/writer-new-theme')]:
            self.assertEqual(self.request(method, path)[0], 404)
        self.check.assert_not_called()
        for m in self.blocked.values(): m.assert_not_called()

if __name__ == '__main__':
    unittest.main(verbosity=2)
