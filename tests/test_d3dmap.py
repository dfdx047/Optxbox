import contextlib
import io
import os
import tempfile
import unittest

from optxbox import d3dmap

GENERATED = """DEFINE_REX_FUNC(sub_82000000) {
loc_82000000:
\t// lis r11,-16384
\t// ori r11,r11,8704
\t// stw r11,0(r3)
\t// bl 0x82000100
\tctx.lr = 0x82000014;
\tsub_82000100(ctx, base);
\t// blr
}
DEFINE_REX_FUNC(sub_82000100) {
loc_82000100:
\t// li r3,0
\t// blr
}
"""


class D3DMapSmoke(unittest.TestCase):
    def test_runs_on_synthetic_codegen(self):
        with tempfile.TemporaryDirectory() as tmp:
            gen = os.path.join(tmp, 'generated')
            os.makedirs(gen)
            with open(os.path.join(gen, 'game_recomp.0.cpp'), 'w') as f:
                f.write(GENERATED)
            out = os.path.join(tmp, 'out')
            with contextlib.redirect_stdout(io.StringIO()) as buf:
                rc = d3dmap.main(['--generated', gen, '--out', out])
            self.assertEqual(rc, 0)
            self.assertIn('2 funcoes lidas', buf.getvalue())
            self.assertTrue(os.path.isfile(os.path.join(out, 'd3d_map.json')))


if __name__ == '__main__':
    unittest.main()
