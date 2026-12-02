"""One package contract for staging, ZIP creation, and provenance validation."""

CONFIG_FILE = 'ern-relics/config.ini'
PROJECT_FILES = {
    CONFIG_FILE: 'config/ern-relics.ini',
    'nightreign-relics.me3': 'config/nightreign-relics.me3',
    'LICENSE': 'LICENSE',
    'ThirdPartyNotices.txt': 'ThirdPartyNotices.txt',
}
PACKAGE_FILES = frozenset(PROJECT_FILES) | {'ern-relics.dll'}
