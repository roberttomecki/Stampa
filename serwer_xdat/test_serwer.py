import http.client
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import unittest

from serwer import create_server


class TestServer(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.file = Path(tmp.name) / "plik testowy.xdat"
        self.data = bytes(range(256)) + bytes(range(209))
        self.file.write_bytes(self.data)
        self.server = create_server(self.file, 0)
        self.addCleanup(self.server.server_close)
        thread = Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.02})
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(self.server.shutdown)

    def request(self, path="/newActivation.xdat", method="GET", **headers):
        client = http.client.HTTPConnection(*self.server.server_address, timeout=4)
        try:
            client.request(method, path, headers=headers)
            response = client.getresponse()
            return response.status, response.headers, response.read()
        finally:
            client.close()

    def test_download(self):
        for path in ["/newActivation.xdat", "/cgi-bin/WebObjects/nam.woa/wo/test_1/2.5.1.1.0"]:
            code, headers, body = self.request(path)
            self.assertEqual((code, body), (200, self.data))
            self.assertEqual(headers["Content-Length"], "465")
            self.assertEqual(headers["Content-Type"], "application/xdat")
            self.assertEqual(headers["Content-Disposition"], "attachment;filename=newActivation.xdat")

    def test_limits(self):
        for path in ["/", "/../serwer.py", "/serwer.py", "/cgi-bin/WebObjects/nam.woa/wa/wl"]:
            self.assertEqual(self.request(path)[0], 404)
        self.assertEqual(self.request(Host="example.invalid")[0], 403)
        self.assertEqual(self.request(Origin="https://example.invalid")[0], 403)
        self.assertEqual(self.request(**{"Sec-Fetch-Site": "cross-site"})[0], 403)

    def test_head_and_changes(self):
        self.file.write_bytes(b"test")
        status, headers, body = self.request(method="HEAD")
        self.assertEqual((status, headers["Content-Length"], body), (200, "4", b""))
        self.assertEqual(self.request()[2], b"test")
        self.file.write_bytes(b"")
        self.assertEqual(self.request()[0], 503)
        self.file.unlink()
        self.assertEqual(self.request()[0], 503)


if __name__ == "__main__":
    unittest.main()
