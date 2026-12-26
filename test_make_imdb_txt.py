"""Exercise the generator with a one-movie JOB archive. No download is needed."""

import io
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest


class ImdbGeneratorTest(unittest.TestCase):
    def test_large_and_small_formats(self):
        csv_files = {
            "kind_type": "1,movie",
            "title": "12,A Film,,1,2003",
            "company_type": "2,production companies",
            "company_name": "13,A Studio,[us]",
            "movie_companies": "14,12,13,2,US only",
            "info_type": "3,rating\n4,release dates\n5,votes",
            "movie_info_idx": "15,12,3,7.5\n16,12,5,42",
            "movie_info": "17,12,4,May 2003",
            "keyword": "18,travel",
            "movie_keyword": "19,12,18",
            "role_type": "6,actor",
            "name": "20,Alex,,,m",
            "char_name": "21,Lee",
            "cast_info": "22,20,12,21,,1,6",
        }
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            with tarfile.open(work / "imdb.tgz", "w:gz") as archive:
                for name, rows in csv_files.items():
                    data = (rows + "\n").encode()
                    entry = tarfile.TarInfo(name + ".csv")
                    entry.size = len(data)
                    archive.addfile(entry, io.BytesIO(data))

            script = Path(__file__).resolve().with_name("make_imdb_txt.py")
            subprocess.run([sys.executable, script, "--workdir", tmp, "--mode", "both"],
                           cwd=work, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            large = (work / "imdb_large.txt").read_text().splitlines()
            small = (work / "imdb.txt").read_text().splitlines()

        schema = {}
        data_tables = set()
        for line in large:
            if not line or line.startswith("#"):
                continue
            table, *fields = line.split("|")
            if table == "TABLE":
                self.assertFalse(data_tables, "declaration after first data row")
                name, *columns = fields
                self.assertNotIn(name, schema)
                schema[name] = columns
            else:
                self.assertIn(table, schema)
                self.assertEqual(len(fields), len(schema[table]), line)
                for value, column in zip(fields, schema[table]):
                    kind = column.split(":")[1]
                    self.assertIn(kind, ("INT", "STRING"))
                    if kind == "INT":
                        int(value)
                data_tables.add(table)
        self.assertEqual(set(schema), set(csv_files))
        self.assertEqual(data_tables, set(csv_files))
        self.assertIn("TABLE|title|id:INT|title:STRING|kind_id:INT|production_year:INT", large)
        self.assertIn("TABLE|movie_info_idx|id:INT|movie_id:INT|info_type_id:INT|info:STRING", large)
        self.assertIn("movie_info_idx|15|12|3|7.5", large)
        self.assertIn("cast_info|22|20|12|21|6", large)
        self.assertIn("title|12|A_Film|1|2003", large)
        self.assertIn("title|12|A_Film|1|2003", small)
        self.assertFalse(any(line.startswith(("TABLE|", "movie_info_idx|")) for line in small))
