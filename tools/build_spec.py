#!/usr/bin/env python3
"""
Generate model.yaml and the English specification (doc/spec.md) of a model.

English-only port of the official publication pipeline
(publish_data_model/10_generate_model_yaml.py + 20_generate_spec.py),
adapted to the Candidates layout:

    standards/<slug>/standard-metadata.yaml    (licence fallback)
    standards/<slug>/models/<Entity>/schema.json
    standards/<slug>/models/<Entity>/examples/example*.json*
    standards/<slug>/models/<Entity>/notes.yaml  (optional: notesHeader,
                                                  notesMiddle, notesFooter)
writes
    standards/<slug>/models/<Entity>/model.yaml
    standards/<slug>/models/<Entity>/doc/spec.md

The spec keeps the official layout (same sections, same <!-- NN-Section -->
markers, same wording), with these fixes over the original:
  - NGSI-v2 examples are described as JSON (the original said JSON-LD for all);
  - plain "\\n" line endings (the original mixed in "\\r");
  - "integer" stays "integer" in model.yaml (the original turned it into "number");
  - links point to the Candidates repo and the standard's real licence;
  - nested property lists are indented as valid Markdown.
No translation, no API key: English only. Needs only PyYAML.

Usage:
    python3 tools/build_spec.py standards/<slug>/models/<Entity>
    python3 tools/build_spec.py standards/<slug>        # every model of a standard
    python3 tools/build_spec.py --all                   # every model in standards/
"""
import argparse
import copy
import glob
import json
import os
import sys

import yaml

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GITHUB_BASE = "https://github.com/smart-data-models/Candidates/blob/master"
TREE_BASE = "https://github.com/smart-data-models/Candidates/tree/master"

PROPERTY_TYPES = ["Property", "Relationship", "GeoProperty", "LanguageProperty"]
MAX_LEVEL = 8          # same depth limit as 10_generate_model_yaml.py
MAX_LIST_LEVEL = 3     # same depth limit as list_all_properties() in 20_generate_spec.py
MAX_REF_DEPTH = 3      # nested $ref expansions; deeper ones stay as {"$ref": ...}
                       # (heavily cross-linked $defs, e.g. mtconnect, grow exponentially)

LOGO = ('[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/'
        'SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)')
GENERATED_NOTE = (
    "[document generated automatically]"
    "(https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3"
    "/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)"
)
WARNING_TYPES = (
    "<sup><sub>[*] If there is not a type in an attribute is because it could have "
    "several types or different formats/patterns</sub></sup>"
)
UNITS_WARNING = (
    "See [FAQ 10](https://smartdatamodels.org/index.php/faqs/) to get an answer "
    "on how to deal with magnitude units"
)
FOOTER = (
    "---\n"
    "[Smart Data Models](https://smartdatamodels.org) +++ "
    "[Contribution Manual](https://bit.ly/contribution_manual) +++ "
    "[About](https://bit.ly/Introduction_SDM)"
)
DISCLAIMER = (
    "Redistribution and use in source and binary forms, with or without modification, are permitted "
    "provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program"
)
# (label, file, serialization, NGSI flavour, options sentence)
EXAMPLES = [
    ("NGSI-v2 key-values Example", "example.json", "JSON", "NGSI-v2", "key-values",
     "using `options=keyValues`"),
    ("NGSI-v2 normalized Example", "example-normalized.json", "JSON", "NGSI-v2", "normalized",
     "not using options"),
    ("NGSI-LD key-values Example", "example.jsonld", "JSON-LD", "NGSI-LD", "key-values",
     "using `options=keyValues`"),
    ("NGSI-LD normalized Example", "example-normalized.jsonld", "JSON-LD", "NGSI-LD", "normalized",
     "not using options"),
]


# ---------------------------------------------------------------------------
# $ref resolution (local JSON pointers; replaces jsonref with merge_props=True)
# ---------------------------------------------------------------------------

def _pointer(root, ref):
    node = root
    for part in ref[2:].split("/") if ref.startswith("#/") else []:
        part = part.replace("~1", "/").replace("~0", "~")
        node = node[int(part)] if isinstance(node, list) else node[part]
    return node


def resolve_refs(node, root, stack=()):
    """Inline every local "$ref", merging sibling keys over the target.
    A reference already being expanded (recursive definition) is left as
    {"$ref": ...} instead of looping."""
    if isinstance(node, list):
        return [resolve_refs(n, root, stack) for n in node]
    if not isinstance(node, dict):
        return node
    ref = node.get("$ref")
    if isinstance(ref, str) and ref.startswith("#"):
        if ref in stack or len(stack) >= MAX_REF_DEPTH:
            return dict(node)
        try:
            target = copy.deepcopy(_pointer(root, ref))
        except (KeyError, IndexError, ValueError):
            return dict(node)
        resolved = resolve_refs(target, root, stack + (ref,))
        siblings = {k: resolve_refs(v, root, stack) for k, v in node.items() if k != "$ref"}
        if isinstance(resolved, dict):
            merged = dict(resolved)
            merged.update(siblings)
            return merged
        return resolved
    return {k: resolve_refs(v, root, stack) for k, v in node.items()}


# ---------------------------------------------------------------------------
# model.yaml (port of 10_generate_model_yaml.py)
# ---------------------------------------------------------------------------

def parse_description(schema_payload):
    """Split 'Property. Model:'url'. Units:'u'. Text' into x-ngsi + text."""
    output = {}
    purged = str(schema_payload.get("description", "")).replace('"', "")
    parts = purged.split(". ")
    kept = []
    for piece in parts:
        stripped = piece.strip()
        if stripped.rstrip(".") in PROPERTY_TYPES and "type" not in output:
            output["type"] = stripped.rstrip(".")
        elif stripped.startswith("Model:"):
            output["model"] = stripped.replace("'", "").replace("Model:", "").strip()
        elif stripped.startswith("Units:"):
            output["units"] = stripped.replace("'", "").replace("Units:", "").strip()
        else:
            kept.append(piece)
    return output, ". ".join(kept)


def parse_payload(schema_payload, level):
    output = {}
    if level == 1:
        for key in ("allOf", "anyOf", "oneOf"):
            for item in schema_payload.get(key, []):
                if "definitions" in item:
                    output.update(parse_payload(item["definitions"], level + 1))
                elif "properties" in item:
                    output.update(parse_payload(item, level + 1).get("properties", {}))
                else:
                    output.update(parse_payload(item, level + 1))
        if "properties" in schema_payload:
            output.update(parse_payload(schema_payload["properties"], level + 1))
        return output

    if level >= MAX_LEVEL:
        return output
    if isinstance(schema_payload, list):
        for item in schema_payload:
            if isinstance(item, dict):
                output.update(parse_payload(item, level + 1))
        return output
    if not isinstance(schema_payload, dict):
        return output

    for key, value in schema_payload.items():
        if key in ("allOf", "anyOf", "oneOf") and isinstance(value, list):
            output[key] = [
                parse_payload(item, level + 1).get("properties", {}) if isinstance(item, dict) and "properties" in item
                else parse_payload(item, level + 1)
                for item in value
            ]
        elif key == "properties" and isinstance(value, dict):
            output[key] = {}
            for prop, prop_def in value.items():
                output[key][prop] = parse_property(prop_def, level)
        elif key == "description" and isinstance(value, str):
            x_ngsi, description = parse_description(schema_payload)
            output[key] = description
            if x_ngsi:
                output["x-ngsi"] = x_ngsi
        elif isinstance(value, dict):
            output[key] = parse_payload(value, level + 1)
        else:
            output[key] = value
    return output


def parse_property(prop_def, level):
    out = {}
    if not isinstance(prop_def, dict):
        return prop_def
    for item, value in prop_def.items():
        if item in ("allOf", "anyOf", "oneOf") and isinstance(value, list):
            out[item] = [parse_payload(v, level + 1) for v in value]
        elif item == "description":
            x_ngsi, description = parse_description(prop_def)
            out[item] = description
            if x_ngsi:
                out["x-ngsi"] = x_ngsi
        elif item in ("items", "properties") and isinstance(value, (dict, list)):
            out[item] = parse_payload(value, level + 1)
        else:
            out[item] = value
    return out


def load_metadata(model_dir):
    path = os.path.join(os.path.dirname(os.path.dirname(model_dir)), "standard-metadata.yaml")
    try:
        with open(path, encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except (OSError, yaml.YAMLError):
        return {}


def license_url(schema, metadata, rel_model):
    if schema.get("licenseUrl"):
        return schema["licenseUrl"]
    lic = str(metadata.get("license", "")).strip()
    if lic.startswith("http"):
        return lic
    if lic and " " not in lic:
        return f"https://spdx.org/licenses/{lic}.html"
    return f"{TREE_BASE}/{os.path.dirname(os.path.dirname(rel_model))}"


def build_model(schema_raw, entity, metadata, rel_model):
    # Expand references only where they are used: the $defs/definitions
    # section itself is not part of the model and is not expanded.
    body_only = {k: v for k, v in schema_raw.items() if k not in ("$defs", "definitions")}
    schema = resolve_refs(body_only, schema_raw)
    props = parse_payload(schema, 1)

    # Keep the description written in the schema itself where a $ref was expanded
    for prop, prop_def in (schema_raw.get("properties") or {}).items():
        if prop in props and isinstance(prop_def, dict) and "description" in prop_def:
            _, description = parse_description(prop_def)
            props[prop]["description"] = description

    body = {
        "properties": props,
        "type": "object",
        "description": str(schema.get("description", "No description available")).replace('"', ""),
        "required": schema.get("required", []),
        "x-version": schema.get("$schemaVersion", ""),
        "x-model-tags": schema.get("modelTags", ""),
        "x-model-schema": schema.get("$id", ""),
        "x-license-url": license_url(schema, metadata, rel_model),
        "x-disclaimer": schema.get("disclaimer", DISCLAIMER),
        "x-derived-from": schema.get("derivedFrom", ""),
    }
    return {entity: body}


class _Dumper(yaml.SafeDumper):
    pass


def _str_presenter(dumper, data):
    style = "|" if "\n" in data else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)


_Dumper.add_representer(str, _str_presenter)


def dump_yaml(model):
    return yaml.dump(model, Dumper=_Dumper, sort_keys=False, allow_unicode=True,
                     width=4096, default_flow_style=False)


# ---------------------------------------------------------------------------
# spec.md (port of 20_generate_spec.py, English only)
# ---------------------------------------------------------------------------

def one_line(text):
    """Collapse whitespace and escape angle brackets, which GitHub would
    otherwise swallow as HTML tags (e.g. 'urn:ngsi-ld:X:<local id>')."""
    return " ".join(str(text).split()).replace("<", "&lt;").replace(">", "&gt;")


def list_properties(schema, level=1):
    if level >= MAX_LIST_LEVEL:
        return []
    lines = []
    indent = "  " * (level - 1)
    for prop, prop_def in (schema.get("properties") or {}).items():
        if not isinstance(prop_def, dict):
            continue
        if "format" in prop_def:
            type_str = f"[{prop_def['format']}]"
        elif isinstance(prop_def.get("type"), str):
            type_str = f"[{prop_def['type']}]"
        else:
            type_str = "[*]"
        model_url = (prop_def.get("x-ngsi") or {}).get("model")
        if "description" in prop_def:
            text = one_line(prop_def["description"])
            if model_url:
                text = f"{text.rstrip('. ')}. Model: [{model_url}]({model_url})"
            lines.append(f"{indent}- `{prop}{type_str}`: {text}")
        else:
            lines.append(f"{indent}- `{prop}{type_str}`")
        if "properties" in prop_def:
            lines.extend(list_properties(prop_def, level + 1))
    return lines


def section(name, body_parts):
    body = "\n\n".join(p for p in body_parts if p)
    return f"<!-- {name} -->\n" + (body + "\n" if body else "") + f"<!-- /{name} -->"


def build_spec(model_dir, entity, model, model_yaml_text, notes):
    data = model[entity]
    parts = []

    title = f"Entity: {entity}"
    parts.append(section("10-Header", [LOGO, f"{title}\n{'=' * len(title)}"]))

    parts.append(section("15-License", [f"[Open License]({data['x-license-url']})", GENERATED_NOTE]))

    desc = [f"Global description: **{one_line(data['description'])}**"] if data.get("description") else []
    if data.get("x-version"):
        desc.append(f"version: {data['x-version']}")
    parts.append(section("20-Description", desc))

    prop_lines = list_properties(data)
    parts.append(section("30-PropertiesList", [
        "## List of properties", WARNING_TYPES, "\n".join(prop_lines)]))

    required = sorted(data.get("required") or [])
    req_list = "\n".join(f"- `{r}`" for r in required) if required else "- No required properties"
    parts.append(section("35-RequiredProperties", ["Required properties", req_list]))

    parts.append(section("40-NotesYaml", [notes.get("notesHeader", "")]))

    parts.append(section("50-DataModelHeader", [
        "## Data Model description of properties", "Sorted alphabetically (click for details)"]))

    yaml_block = ("<details><summary><strong>full yaml details</strong></summary>\n\n"
                  "```yaml\n" + model_yaml_text.rstrip("\n") + "\n```\n\n</details>")
    parts.append(section("60-ModelYaml", [yaml_block]))

    parts.append(section("70-MiddleNotes", [notes.get("notesMiddle", "")]))

    ex_parts = ["## Example payloads"]
    for label, filename, serialization, flavour, form, option in EXAMPLES:
        path = os.path.join(model_dir, "examples", filename)
        sentence = (f"{serialization} format as {form}. This is compatible with {flavour} when "
                    f"{option} and returns the context data of an individual entity.")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                content = f.read().rstrip("\n")
            ex_parts.append(f"#### {entity} {label}")
            ex_parts.append(f"Here is an example of a {entity} in {sentence}")
            ex_parts.append("<details><summary><strong>show/hide example</strong></summary>\n\n"
                            f"```json\n{content}\n```\n\n</details>")
        else:
            ex_parts.append(f"Not available the example of a {entity} in {sentence}")
    parts.append(section("80-Examples", ex_parts))

    parts.append(section("90-FooterNotes", [notes.get("notesFooter", "")]))
    parts.append(section("95-Units", [UNITS_WARNING]))
    parts.append(section("97-LastFooter", [FOOTER]))

    return "\n\n".join(parts) + "\n"


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------

def process_model(model_dir):
    entity = os.path.basename(os.path.normpath(model_dir))
    schema_path = os.path.join(model_dir, "schema.json")
    try:
        with open(schema_path, encoding="utf-8") as f:
            schema_raw = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR {schema_path}: {e}")
        return False

    rel_model = os.path.relpath(model_dir, REPO_ROOT)
    metadata = load_metadata(model_dir)
    notes = {}
    notes_path = os.path.join(model_dir, "notes.yaml")
    if os.path.exists(notes_path):
        with open(notes_path, encoding="utf-8") as f:
            notes = yaml.safe_load(f) or {}

    model = build_model(schema_raw, entity, metadata, rel_model)
    model_yaml_text = dump_yaml(model)
    with open(os.path.join(model_dir, "model.yaml"), "w", encoding="utf-8") as f:
        f.write(model_yaml_text)

    spec = build_spec(model_dir, entity, model, model_yaml_text, notes)
    os.makedirs(os.path.join(model_dir, "doc"), exist_ok=True)
    with open(os.path.join(model_dir, "doc", "spec.md"), "w", encoding="utf-8") as f:
        f.write(spec)
    print(f"{rel_model}: model.yaml + doc/spec.md ({len(model[entity]['properties'])} properties)")
    return True


def find_models(path):
    path = os.path.abspath(path)
    if os.path.exists(os.path.join(path, "schema.json")):
        return [path]
    return sorted(os.path.dirname(p) for p in glob.glob(os.path.join(path, "models", "*", "schema.json")))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", nargs="?", help="a models/<Entity> directory or a standards/<slug> directory")
    ap.add_argument("--all", action="store_true", help="process every model under standards/")
    args = ap.parse_args()

    if args.all:
        model_dirs = sorted(os.path.dirname(p) for p in
                            glob.glob(os.path.join(REPO_ROOT, "standards", "*", "models", "*", "schema.json")))
    elif args.path:
        model_dirs = find_models(args.path)
    else:
        ap.error("provide a model or standard directory, or --all")
    if not model_dirs:
        print("No models found")
        sys.exit(1)
    failed = [d for d in model_dirs if not process_model(d)]
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
