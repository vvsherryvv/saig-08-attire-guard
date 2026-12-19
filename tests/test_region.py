import pytest
from fastapi import HTTPException

from backend.app.infrastructure.images import crop_box


@pytest.mark.parametrize("box", [[0, 0, 0.01, 1], [-1, 0, 1, 1], [0, 1, 1, 0]])
def test_observation_rejects_invalid_regions(box):
    with pytest.raises(HTTPException) as error:
        crop_box(box)
    assert error.value.status_code == 422
