import hashlib
import json
import re
import sys
from itertools import product
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "fixtures/brief.json").read_bytes()
COORDINATE = "ehsandto/layer-canvas/" + "a" * 40 + "/fixtures/brief.json"
DIGEST = hashlib.sha256(SOURCE).hexdigest()
LAYERS = [
    {"color": "BLUE", "box": [0, 0, 3, 3]},
    {"color": "RED", "box": [1, 1, 3, 2]},
    {"color": "CLEAR", "box": [2, 1, 1, 1]},
]


@pytest.fixture
def canvas(direct_deploy):
    instance = direct_deploy(str(ROOT / "contracts/LayerCanvas.py"), COORDINATE, DIGEST)
    return instance, sys.modules[type(instance._instance).__module__]


def mock(vm, layers=LAYERS, *, tamper=False):
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + COORDINATE) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {},
                                     "body": SOURCE + (b" " if tamper else b"")},
    })
    vm.mock_llm(".*LAYER CANVAS PAINTING BRIEF.*", json.dumps({"layers": layers}))


def test_pixel_provenance_and_exposure(canvas, direct_vm):
    contract, _ = canvas
    mock(direct_vm)
    assert contract.render() == DIGEST
    assert direct_vm.run_validator()
    assert contract.get_brief()["source"].encode() == SOURCE
    assert contract.pixel(1, 1) == {"color": "RED", "layer": 2}
    assert contract.pixel(2, 1) == {"color": "EMPTY", "layer": 3}
    assert contract.pixel(3, 0) == {"color": "EMPTY", "layer": 0}
    assert contract.exposure() == {"by_layer": [1, 5, 5, 1], "by_color": {"EMPTY": 2, "BLUE": 5, "RED": 5}}
    direct_vm.clear_mocks()
    assert contract.render() == DIGEST


def test_validator_checks_order_coordinates_and_source(canvas, direct_vm):
    contract, _ = canvas
    mock(direct_vm)
    contract.render()
    mock(direct_vm, [LAYERS[1], LAYERS[0], LAYERS[2]])
    assert not direct_vm.run_validator()
    mock(direct_vm, [*LAYERS[:2], {"color": "CLEAR", "box": [1, 1, 1, 1]}])
    assert not direct_vm.run_validator()
    mock(direct_vm, tamper=True)
    assert not direct_vm.run_validator()


@pytest.mark.parametrize(("layers", "message"), [
    (None, "Painting instructions unresolved"),
    ([{"color": "BLUE", "box": [3, 1, 2, 1]}], "Painting brief acquisition or interpretation failed"),
])
def test_invalid_layer_leaves_canvas_pending(canvas, direct_vm, layers, message):
    contract, _ = canvas
    mock(direct_vm, layers)
    with direct_vm.expect_revert(message):
        contract.render()
    assert contract.get_brief()["status"] == "PENDING"


def test_all_small_rasters_and_top_slot(canvas):
    _, module = canvas
    boxes = [(x, y, w, h) for x, y in product(range(2), repeat=2)
             for w in range(1, 3 - x) for h in range(1, 3 - y)]
    for layers in product(boxes, repeat=3):
        raster = module.paint(2, [{"box": box} for box in layers])
        for x, y in product(range(2), repeat=2):
            covering = [i for i, (a, b, w, h) in enumerate(layers, 1) if a <= x < a + w and b <= y < b + h]
            assert module.layer_at(raster, y * 2 + x) == max(covering, default=0)
    top = module.paint(8, [{"box": [7, 7, 1, 1]}] * 15)
    assert module.layer_at(top, 63) == 15
    assert top.bit_length() == 256
