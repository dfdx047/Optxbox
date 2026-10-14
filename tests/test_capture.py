import json
import os
import tempfile
import unittest

from optxbox import cvars, profile, report
from optxbox.dfc import Capture, parse_fetches
from optxbox.patterns import Analysis

from . import synth


class CaptureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.path = synth.dbz3_like(os.path.join(cls.tmp.name, 'synth.dfc'))
        cls.cap = Capture(cls.path)
        cls.an = Analysis(cls.cap, profile.load(), 'mali')
        cls.result = cls.an.run()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_ucode_fetches(self):
        tex, vtx, ntf = parse_fetches(synth.ucode_vs_pos_uv())
        self.assertEqual(tex, set())
        self.assertEqual(vtx, [(95, 4, 0, 37), (95, 4, 2, 37)])
        self.assertEqual(parse_fetches(synth.ucode_ps_tfetch(3))[2], 3)

    def test_parse_frames_and_resolve_draws(self):
        self.assertEqual([f.index for f in self.cap.frames], [0, 1])
        fr = self.cap.frames[0]
        # os draws de copia (RB_MODECONTROL = 6) dobram-se nos resolves
        self.assertEqual(len(fr.resolves), 5)
        self.assertEqual(len(fr.draws), 11)
        restore = [d for d in fr.draws if d.ps == synth.COPY_PS][0]
        self.assertEqual(restore.verts[1], [(1280.0, 0.0), (1.0, 0.0)])

    def ids(self):
        return {f['id']: f for f in self.result['findings']}

    def test_patterns_detected(self):
        f = self.ids()
        self.assertEqual(f['A_clear_msaa']['occurrences_per_frame'], 1.0)
        self.assertEqual(f['B_depth_restore_as_color']['occurrences_per_frame'], 1.0)
        self.assertEqual(f['C_identity_restore']['occurrences_per_frame'], 1.0)
        self.assertEqual(f['D_unread_resolve']['occurrences_per_frame'], 1.0)
        # a copia da profundidade so e lida pelo restauro B
        self.assertEqual(f['D_restore_only_resolve']['occurrences_per_frame'], 1.0)
        # o efeito com o mesmo PS e vertices transformados nao conta como restauro
        self.assertEqual(f['C_identity_restore']['details']['same_ps_non_restore_draws_per_frame'], 1.0)

    def test_deterministic_json_and_cvars(self):
        again = Analysis(Capture(self.path), profile.load(), 'mali').run()
        self.assertEqual(json.dumps(again, sort_keys=True), json.dumps(self.result, sort_keys=True))
        text = cvars.generate(self.result)
        for line in ('dbz3_clear_to_1x = true', 'dbz3_skip_depth_restore = true',
                     'dbz3_rt_elide_restores = true', 'dbz3_rt_restore_identity_only = true'):
            self.assertIn(line, text)

    def test_markdown_reports(self):
        md = report.analysis_md(self.result)
        self.assertIn('O que tentar', md)
        tl = report.timeline_md(report.timeline_data(self.cap, self.an, 0, True))
        self.assertIn('[A]', tl)
        self.assertIn('swap frontbuffer=10C00000', tl)


if __name__ == '__main__':
    unittest.main()
