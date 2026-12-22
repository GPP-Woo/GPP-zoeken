import base64
import io

from django.test import SimpleTestCase

import py7zr

from ..tasks import _iter_7z_content


def _read_7z(archive: io.BytesIO) -> list[tuple[bytes, int]]:
    return [(file.read(), size) for file, size in _iter_7z_content(archive)]


class SevenZipContentTests(SimpleTestCase):
    def test_absolute_member_name_gives_the_archived_bytes(self):
        # printf archived > a.txt && 7z a -mx=0 abs.7z a.txt
        # 7z rn abs.7z a.txt /etc/os-release
        archive = base64.b64decode(
            "N3q8ryccAAQcd5yjCAAAAAAAAABaAAAAAAAAAHf9SqVhcmNoaXZlZAEEBgABCQgABwsBAAEB"
            "AAwIAAgKAf5psWEAAAUBESEALwBlAHQAYwAvAG8AcwAtAHIAZQBsAGUAYQBzAGUAAAAZAgAA"
            "FAoBAET4R2KOkd0BFQYBACCAtIEAAA=="
        )

        self.assertEqual(_read_7z(io.BytesIO(archive)), [(b"archived", 8)])

    def test_repeated_member_names_keep_their_own_size(self):
        archive = io.BytesIO()
        with py7zr.SevenZipFile(archive, mode="w") as writer:
            writer.writestr(b"A" * 3000, "a.txt")
            writer.writestr(b"small", "a.txt")
        archive.seek(0)
