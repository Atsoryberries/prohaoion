#!/usr/bin/env python3
"""Add licensed Tatoeba examples and Traditional Chinese translations to the vocabulary."""

import argparse
import json
import re
import subprocess
import sys
import tarfile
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
    value = unicodedata.normalize("NFKC", str(text or "").strip())
    return re.sub(r'[\s、。．，？！「」『』！？：；〜～…・()（）\[\]{}~"“”!?.,;:]+', "", value)


def index_lemma(token):
    value = re.sub(r"\{[^{}]*\}", "", token)
    value = re.sub(r"\([^()]*\)", "", value)
    value = re.sub(r"\[\d+\]", "", value)
    value = re.sub(r"\(#\d+\)", "", value)
    return value.strip("~")


def index_surface(token):
    match = re.search(r"\{([^{}]*)\}", token)
    return match.group(1) if match else index_lemma(token)


def translation_rank(row):
    return (
        STATUS_PRIORITY.get(row.get("status"), 9),
        TRANSLATION_PRIORITY.get(row.get("translationSource"), 9),
        len(str(row.get("japanese", ""))),
        int(row["sourceSentenceID"]),
    )


def read_index_archive(path, vocabulary, translations):
    candidates = {}
    considered = 0
    verified = 0
    mismatches = 0

    with tarfile.open(path, "r:bz2") as archive:
        member = next(
            (item for item in archive.getmembers() if item.name.endswith("jpn_indices.csv")),
            None,
        )
        if member is None:
            raise ValueError("Archive does not contain jpn_indices.csv.")
        source = archive.extractfile(member)
        if source is None:
            raise ValueError("Could not read jpn_indices.csv from archive.")

        for raw_line in source:
            columns = raw_line.decode("utf-8").rstrip("\r\n").split("\t", 2)
            if len(columns) != 3:
                continue
            sentence_id, _, indexed_text = columns
            rows = translations.get(sentence_id, [])
            if not rows:
                continue
            considered += 1

            tokens = indexed_text.split()
            reconstructed = "".join(index_surface(token) for token in tokens)
            matching_rows = [
                row
                for row in rows
                if text_key(row.get("japanese")) == text_key(reconstructed)
            ]
            if not matching_rows:
                mismatches += 1
                continue
            verified += 1
            translation = min(matching_rows, key=translation_rank)

            for token in tokens:
                word = vocabulary.get(index_lemma(token))
                if word is None or (word.get("exampleJa") and word.get("exampleZh")):
                    continue
                candidate = (translation_rank(translation), word, translation)
                previous = candidates.get(word["ja"])
                if previous is None or candidate[0] < previous[0]:
                    candidates[word["ja"]] = candidate

    return list(candidates.values()), considered, verified, mismatches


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
        "--jpn-indices-tar",
        type=Path,
        required=True,
        help="Tatoeba jpn_indices.tar.bz2 archive",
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
    if not args.jpn_indices_tar.is_file() or not args.translations.is_file():
        parser.error("Both source data files must exist.")

    vocabulary = read_words(args.vocabulary)
    translations = read_translations(args.translations)
    selections, considered, verified, mismatches = read_index_archive(
        args.jpn_indices_tar,
        {word.get("ja"): word for word in vocabulary},
        translations,
    )

    converted = to_traditional(
        [translation["translationZh"].strip() for _, _, translation in selections]
    )
    for (_, word, translation), zh in zip(selections, converted):
        sentence_id = str(translation["sourceSentenceID"])
        word.update(
            {
                "exampleJa": translation["japanese"],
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
                "translatedIndexSentences": considered,
                "verifiedSentencePairs": verified,
                "skippedSentenceIdTextMismatches": mismatches,
                "translationSources": dict(sorted(source_counts.items())),
                "output": str(output),
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, KeyError, tarfile.TarError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
