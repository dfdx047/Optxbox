import os
import tempfile
import unittest

from optxbox import perflog

LINES = """[2026-10-14 03:08:05.850] [info] [core] [t1] Vulkan device 'Mali-G57': API 1.3.225, vendor 0x13B5
[2026-10-14 03:08:18.725] [info] [gpu] [t2] dbz3: perf fps=60.0 frames=300 window=5.00s max_frame_ms=22.1 backend=vulkan cfg=scale:1x1 msaa:false cp_wait=12.5ms/f gpu_ms avg=10.2 max=14.2 >16.7=0 >20=0 | outros=0.24ms desenho=5.97ms/3p transfer=0.49ms/1p resolve=1.73ms/0p texturas=0.44ms/0p swap=1.36ms/0p draws=6 | pior: outros=0.4 desenho=9.1 | resolves=2.0/f (1.84 Mpx, atalho=4.0, sem_memoria=4.0) 1280x720:2.0 | cargas=1.5/f
[2026-10-14 03:08:19.000] [info] [gpu] [t2] dbz3: fins de passe 3.4/f | barreira de imagem (amostrar):0 2.0/f | mudanca_de_render_target:0 1.0/f | command_processor.cpp:6103 0.4/f
[2026-10-14 03:08:23.725] [info] [gpu] [t2] dbz3: perf fps=22.0 frames=110 window=5.00s max_frame_ms=60.0 backend=vulkan cfg=scale:1x1 msaa:false cp_wait=1.0ms/f gpu_ms avg=46.0 max=50.0 >16.7=110 >20=110 | outros=1.00ms desenho=24.06ms/22p transfer=2.70ms/5p resolve=12.00ms/0p texturas=0.00ms/0p swap=1.40ms/0p draws=400 | pior: outros=2 | resolves=21.0/f (10.07 Mpx, atalho=17.5, sem_memoria=17.5) 1280x720:10.0 320x184:5.0 | cargas=0.0/f
[2026-10-14 03:08:24.000] [info] [gpu] [t2] dbz3: fins de passe 28.0/f | barreira de imagem (amostrar):0 15.0/f | mudanca_de_render_target:0 13.0/f
[2026-10-14 03:08:25.000] [info] [gpu] [t2] dbz3: perfil por draw: 400 draws, 120.5 ms (custo fixo por passe 0.003 ms) | PS F5F4D761A981B87D 5.13ms/1d | PS 4DFCBC49057E5721 2.72ms/1d
[2026-10-14 03:08:26.000] [info] [gpu] [t2] dbz3: rt_direct: 1200 resolves eliminados, 600 restauros ignorados (600 frames)
"""


class PerfLogTests(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix='.log')
        with os.fdopen(fd, 'w') as f:
            f.write(LINES)

    def tearDown(self):
        os.unlink(self.path)

    def test_parse_and_filter(self):
        log = perflog.parse(self.path)
        self.assertEqual(log['device'], 'Mali-G57')
        self.assertEqual(len(log['windows']), 2)
        self.assertEqual(log['windows'][1]['desenho_passes'], 22)
        self.assertEqual(log['windows'][1]['resolve_sizes'], {'1280x720': 10.0, '320x184': 5.0})
        self.assertIn('command_processor.cpp:6103', log['pass_ends'][0]['causes'])
        s = perflog.summarize(log, min_draws=200)
        self.assertEqual(s['windows'], 1)
        self.assertEqual(s['gpu_ms']['avg'], 46.0)
        self.assertEqual(s['pass_ends']['avg'], 28.0)
        self.assertEqual(s['pass_end_causes']['mudanca_de_render_target'], 13.0)
        self.assertEqual(s['rt_direct']['resolves_elided_per_frame'], 2.0)
        self.assertEqual(s['per_draw']['ps'][0]['ps'], 'F5F4D761A981B87D')

    def test_compare(self):
        log = perflog.parse(self.path)
        a = perflog.summarize(log, max_draws=100)
        b = perflog.summarize(log, min_draws=200)
        rows = {r['metric']: r for r in perflog.compare(a, b)['rows']}
        self.assertEqual(rows['gpu_ms avg']['delta'], 35.8)
        self.assertFalse(rows['gpu_ms avg']['better'])
        self.assertFalse(rows['fps avg']['better'])


if __name__ == '__main__':
    unittest.main()
