from pathlib import Path

import pytest
from pytest import FixtureRequest


@pytest.fixture(scope='session')
def project_root_dir() -> Path:
    return Path(__file__).parents[1]


@pytest.fixture(scope='session')
def assets_dir(project_root_dir: Path) -> Path:
    return project_root_dir.joinpath('assets')


@pytest.fixture(
    params=[
        ('cozette', 'cozette.dfont'),
        ('cozette', 'cozette_hidpi.dfont'),
        ('cozette', 'cozettecrossedseven.dfont'),
        ('cozette', 'cozettecrossedseven_hidpi.dfont'),
        ('cozette', 'CozetteVector.dfont'),
        ('cozette', 'CozetteVectorBold.dfont'),
        ('cozette', 'CozetteCrossedSevenVector.dfont'),
        ('cozette', 'CozetteCrossedSevenVectorBold.dfont'),
        ('spleen', 'spleen-5x8.dfont'),
        ('spleen', 'spleen-6x12.dfont'),
        ('spleen', 'spleen-8x16.dfont'),
        ('spleen', 'spleen-12x24.dfont'),
        ('spleen', 'spleen-16x32.dfont'),
        ('spleen', 'spleen-32x64.dfont'),
        ('eldur', 'eldur.dfont'),
        ('eldur', 'eldur2x.dfont'),
        ('harfbuzz', 'DFONT.dfont'),
    ],
    ids=repr,
)
def test_font_path(
        request: FixtureRequest,
        assets_dir: Path,
) -> Path:
    font_dir, font_file_name = request.param
    return assets_dir.joinpath(font_dir, font_file_name)
