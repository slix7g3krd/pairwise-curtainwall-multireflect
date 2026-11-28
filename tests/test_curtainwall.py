import pytest
import graphics.curtainwall as mod

CASES = [
    ("cw_multilayer_fresnel", (1,)),
    ("cw_floor_uv_reproject", (1,)),
    ("cw_probe_generation_sync", (1,)),
    ("cw_refraction_depth", (1,)),
    ("cw_emissive_bloom_separate", (1,)),
    ("cw_aniso_floor_texture", (1,)),
    ("cw_night_reflection_lag", (1,)),
    ("load_curtainwall", (1,)),
    ("build_facade", (1,)),
    ("present_curtainwall", (1,)),
    ("validate_curtainwall", (1,)),
    ("metrics_curtainwall", (1,)),
    ("audit_curtainwall", (1,)),
    ("fallback_curtainwall", (1,)),
    ("determinism_curtainwall", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
