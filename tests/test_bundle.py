import os
import tempfile
import unittest
import zipfile

from optxbox import bundle

LOG = """[2026-10-14 03:06:14.493] [info] [gpu] [t1] dbz3: perf fps=59.3 frames=297 window=5.01s max_frame_ms=48.0 backend=vulkan cfg=scale:1x1 msaa:false cp_wait=9.5ms/f gpu_ms avg=14.9 max=19.3 >16.7=44 >20=0 | outros=0.29ms desenho=7.94ms/19p transfer=0.12ms/6p resolve=6.22ms/0p texturas=0.00ms/0p swap=0.29ms/0p draws=454 | pior: outros=0.3 | resolves=19.7/f (9.60 Mpx, atalho=19.7, sem_memoria=19.7) 1280x720:9.6
[2026-10-14 03:06:29.807] [info] [gpu] [t1] dbz3: fins de passe 27.1/f | barreira de imagem (amostrar):0 14.4/f | mudanca_de_render_target:0 6.1/f
[2026-10-14 03:06:30.000] [error] [gpu] [t1] Vulkan IssueDraw failed at render_target_update (prim_type=4)
[2026-10-14 03:06:31.000] [info] [gpu] [t1] dbz3: Clear 4x (pitch 640, cor) desenhado direto na imagem 1x
"""


class BundleTest(unittest.TestCase):
    def test_zip_report(self):
        d = tempfile.mkdtemp()
        z = os.path.join(d, 'DragonFury-logs-test.zip')
        with zipfile.ZipFile(z, 'w') as f:
            f.writestr('aparelho.txt', 'Dragon Fury 0.3.0\nAparelho: Teste\n')
            f.writestr('cvars.txt', 'dbz3_fx_bloom = false\n')
            f.writestr('logs/dragonfury_last.log', LOG)
        r = bundle.summarize_bundle(z)
        self.assertEqual(r['fight']['windows'], 1)
        self.assertAlmostEqual(r['fight']['gpu_ms']['avg'], 14.9)
        md = bundle.report_md([r])
        self.assertIn('dbz3_fx_bloom = false', md)
        self.assertIn('IssueDraw failed', md)
        self.assertIn('Clear 4x', md)


if __name__ == '__main__':
    unittest.main()
