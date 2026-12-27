#!/usr/bin/env python3
"""Add licensed Tatoeba examples and Traditional Chinese translations to the vocabulary."""

import argparse
import json
import subprocess
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path


TRANSLATION_PRIORITY = {
    "manual_review": 0,
    "tatoeba_direct": 1,
    "tatoeba_english_pivot": 2,
    "opus_mt_en_zh": 3,
}
STATUS_PRIORITY = {"reviewed": 0, "direct": 1, "generated": 2}


def read_words(path):
    payload = json.loads(path.read_text(encoding="utf-8"))
    return payload if isinstance(payload, list) else payload.get("words", [])


def read_openjlpt(zip_path):
    from zipfile import ZipFile

    entries = {}
    with ZipFile(zip_path) as archive:
        for level in ("n5", "n4", "n3", "n2", "n1"):
            name = f"json/vocab/{level}.json"
            rows = json.loads(archive.read(name).decode("utf-8"))
            for row in rows:
                entries.setdefault(row["word"], row)
    return entries


def read_translations(path):
    by_sentence_id = defaultdict(list)
    with path.open(encoding="utf-8") as source:
        for line_number, line in enumerate(source, 1):
            try:
                row = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(f"Invalid JSON on line {line_number}: {error}") from error
            if row.get("type") != "translation":
                continue
            sentence_id = str(row.get("sourceSentenceID", "")).strip()
            if sentence_id and row.get("translationZh"):
                by_sentence_id[sentence_id].append(row)
    return by_sentence_id


def text_key(text):
    return unicodedata.normalize("NFC", str(text or "").strip())


def translation_rank(row, sentence):
    return (
        STATUS_PRIORITY.get(row.get("status"), 9),
        TRANSLATION_PRIORITY.get(row.get("translationSource"), 9),
        len(text_key(sentence.get("ja"))),
        int(row["sourceSentenceID"]),
    )


def to_traditional(texts):
    try:
        result = subprocess.run(
            ["opencc", "-c", "s2twp"],
            input="".join(f"{text}\n" for text in texts),
            text=True,
            capture_output=True,
            check=True,
        )
    except FileNotFoundError as error:
        raise RuntimeError("OpenCC is required; install it and retry.") from error
    except subprocess.CalledProcessError as error:
        raise RuntimeError(f"OpenCC conversion failed: {error.stderr.strip()}") from error

    converted = result.stdout.splitlines()
    if len(converted) != len(texts):
        raise RuntimeError("OpenCC returned an unexpected number of converted lines.")
    return converted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--vocabulary",
        type=Path,
        default=Path("data/vocabulary-40000.json"),
    )
    parser.add_argument(
        "--openjlpt-zip",
        type=Path,
        required=True,
        help="OpenJLPT openjlpt-data.zip release asset",
    )
    parser.add_argument(
        "--translations",
        type=Path,
        required=True,
        help="Oboe-Japanese example-translations-zh.jsonl",
    )
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if not args.vocabulary.is_file():
        parser.error(f"Vocabulary file not found: {args.vocabulary}")
    if not args.openjlpt_zip.is_file() or not args.translations.is_file():
        parser.error("Both source data files must exist.")

    vocabulary = read_words(args.vocabulary)
    openjlpt = read_openjlpt(args.openjlpt_zip)
    translations = read_translations(args.translations)

    selections = []
    considered = 0
    id_text_mismatches = 0
    for word in vocabulary:
        if word.get("exampleJa") and word.get("exampleZh"):
            continue
        source_word = openjlpt.get(word.get("ja", ""))
        if not source_word:
            continue

        candidates = []
        for sentence in source_word.get("examples", []):
            sentence_id = str(sentence.get("tatoeba_id", ""))
            rows = translations.get(sentence_id, [])
            if rows:
                considered += 1
            matching_rows = [
                row
                for row in rows
                if text_key(row.get("japanese")) == text_key(sentence.get("ja"))
            ]
            if rows and not matching_rows:
                id_text_mismatches += 1
            for row in matching_rows:
                candidates.append((translation_rank(row, sentence), sentence, row))

        if candidates:
            _, sentence, translation = min(candidates, key=lambda candidate: candidate[0])
            selections.append((word, sentence, translation))

    converted = to_traditional(
        [translation["translationZh"].strip() for _, _, translation in selections]
    )
    for (word, sentence, translation), zh in zip(selections, converted):
        sentence_id = str(sentence["tatoeba_id"])
        word.update(
            {
                "exampleJa": sentence["ja"],
                "exampleZh": zh,
                "exampleSentenceId": sentence_id,
                "exampleTranslationSource": translation.get("translationSource", ""),
                "exampleTranslationStatus": translation.get("status", ""),
            }
        )

    output = args.output or args.vocabulary
    output.write_text(
        json.dumps({"words": vocabulary}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    source_counts = defaultdict(int)
    for _, _, translation in selections:
        source_counts[translation.get("translationSource", "unknown")] += 1
    print(
        json.dumps(
            {
                "vocabularyEntries": len(vocabulary),
                "matchedWords": len(selections),
                "matchedTranslationRecordsConsidered": considered,
                "skippedSentenceIdTextMismatches": id_text_mismatches,
                "translationSources": dict(sorted(source_counts.items())),
                "output": str(output),
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, KeyError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
