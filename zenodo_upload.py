#!/usr/bin/env python3
"""
Zenodo uploader for the Tau Sistémico dengue EWS preprint (final_v1 snapshot).

Usage (recommended - never put your token in command history):

    # 1. Prepare the reproducible zip (safe, no token needed)
    python zenodo_upload.py --prepare

    # 2. Upload to Zenodo (uses env var - safest)
    export ZENODO_TOKEN="your-personal-access-token-here"
    python zenodo_upload.py --upload

    # Test first on the sandbox (no real DOI)
    python zenodo_upload.py --upload --sandbox

    # Or pass token directly (less safe for history)
    python zenodo_upload.py --upload --token "$ZENODO_TOKEN"

After upload the script prints the deposit page URL.
Review everything on the Zenodo web interface, add any missing
communities/subjects if desired, then click "Publish".

Requirements: Python 3 + requests (pip install requests if needed).

The script uploads two files:
  - tau_sistemic_dengue_ews_preprint.pdf
  - tau_sistemic_dengue_ews_preprint_final_v1_reproducible_package.zip
    (contains: manuscript/ .tex + all source code, figures, results, README)

The rich metadata (title, abstract, your ORCID, prior related works,
keywords, subjects, CC-BY-4.0 license, etc.) is loaded from zenodo_metadata.json
and applied automatically.
"""

import argparse
import json
import os
import sys
import zipfile
from pathlib import Path
from typing import Optional

try:
    import requests
except ImportError:
    print("ERROR: 'requests' package is required. Install with: pip install requests")
    sys.exit(1)

# --- Configuration -----------------------------------------------------------

PROJECT_ROOT = Path(__file__).parent.resolve()
METADATA_FILE = PROJECT_ROOT / "zenodo_metadata.json"

# Files/folders that go into the professional reproducible zip
ZIP_INCLUDE = [
    "manuscript/tau_sistemic_dengue_ews_preprint.tex",
    "manuscript/tau_sistemic_dengue_ews_preprint.pdf",
    "code/",
    "figures/",
    "results/",
    "README.md",
    "final_implementation_summary.md",
]

# Patterns to never include (safety)
ZIP_EXCLUDE_PATTERNS = [
    ".DS_Store",
    "__pycache__",
    "*.pyc",
    ".git*",
    "docs/",                 # internal notes only
    "zenodo_upload.py",      # this helper
    "zenodo_metadata.json",  # this helper
    "*.zip",                 # any previous zips
]

ZENODO_API = "https://zenodo.org/api"
ZENODO_SANDBOX_API = "https://sandbox.zenodo.org/api"

# Nice names inside the deposit
PDF_FILENAME = "tau_sistemic_dengue_ews_preprint.pdf"
ZIP_FILENAME = "tau_sistemic_dengue_ews_preprint_final_v1_reproducible_package.zip"


def load_metadata() -> dict:
    if not METADATA_FILE.exists():
        print(f"ERROR: {METADATA_FILE} not found.")
        sys.exit(1)
    with open(METADATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if "metadata" not in data:
        print("ERROR: zenodo_metadata.json must contain a top-level 'metadata' key.")
        sys.exit(1)
    return data["metadata"]


def should_include(path: Path) -> bool:
    rel = path.relative_to(PROJECT_ROOT)
    rel_str = str(rel)

    # explicit excludes
    for pat in ZIP_EXCLUDE_PATTERNS:
        if pat.endswith("/"):
            if rel_str.startswith(pat) or rel_str == pat.rstrip("/"):
                return False
        elif pat.startswith("*."):
            if rel.suffix == pat[1:]:
                return False
        elif pat in rel_str:
            return False

    # only include things we explicitly want (or their parents)
    for inc in ZIP_INCLUDE:
        if rel_str == inc or rel_str.startswith(inc):
            return True
    return False


def create_reproducible_zip(output_path: Path) -> Path:
    """Create a clean, professional zip of the final_v1 reproducible package."""
    print(f"Creating reproducible package: {output_path.name}")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(PROJECT_ROOT):
            root_path = Path(root)
            for name in files:
                fpath = root_path / name
                if should_include(fpath):
                    arcname = fpath.relative_to(PROJECT_ROOT)
                    zf.write(fpath, arcname)
                    print(f"  + {arcname}")

    size_mb = output_path.stat().st_size / (1024 * 1024)
    print(f"Zip created: {output_path} ({size_mb:.2f} MB)")
    return output_path


def get_api_base(sandbox: bool) -> str:
    return ZENODO_SANDBOX_API if sandbox else ZENODO_API


def create_deposition(api_base: str, token: str, metadata: dict) -> dict:
    """Create a new empty deposition (draft record)."""
    url = f"{api_base}/deposit/depositions"
    headers = {"Authorization": f"Bearer {token}"}
    # Zenodo expects the metadata wrapped when creating
    payload = {"metadata": metadata}
    resp = requests.post(url, json=payload, headers=headers, timeout=60)
    if resp.status_code != 201:
        print("ERROR creating deposition:")
        print(resp.text)
        sys.exit(1)
    return resp.json()


def get_bucket_url(deposition: dict) -> str:
    return deposition["links"]["bucket"]


def upload_file_to_bucket(bucket_url: str, token: str, filepath: Path, remote_name: str) -> None:
    """Upload a single file to the deposition bucket."""
    url = f"{bucket_url}/{remote_name}"
    headers = {"Authorization": f"Bearer {token}"}
    print(f"Uploading {remote_name} ...")
    with open(filepath, "rb") as f:
        resp = requests.put(url, data=f, headers=headers, timeout=300)
    if resp.status_code not in (200, 201):
        print(f"ERROR uploading {remote_name}:")
        print(resp.text)
        sys.exit(1)
    print(f"  ✓ Uploaded {remote_name} ({filepath.stat().st_size / 1024:.0f} KB)")


def update_deposition_metadata(api_base: str, dep_id: int, token: str, metadata: dict) -> None:
    """Apply (or update) rich metadata on the existing draft deposition."""
    url = f"{api_base}/deposit/depositions/{dep_id}"
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"metadata": metadata}
    resp = requests.put(url, json=payload, headers=headers, timeout=60)
    if resp.status_code not in (200, 201):
        print("WARNING: Could not update metadata (you can still edit it on the web):")
        print(resp.text)
    else:
        print("Metadata updated successfully on Zenodo.")


def main():
    parser = argparse.ArgumentParser(description="Prepare and/or upload Tau Sistémico preprint to Zenodo.")
    parser.add_argument("--prepare", action="store_true", help="Only build the reproducible zip (no upload).")
    parser.add_argument("--upload", action="store_true", help="Perform the upload (requires token).")
    parser.add_argument("--token", type=str, default=None, help="Zenodo personal access token (prefer env var ZENODO_TOKEN).")
    parser.add_argument("--sandbox", action="store_true", help="Use sandbox.zenodo.org (for testing, no real DOI).")
    args = parser.parse_args()

    if not args.prepare and not args.upload:
        parser.print_help()
        print("\nTip: Start with --prepare to generate the zip, then --upload.")
        sys.exit(0)

    metadata = load_metadata()
    title = metadata.get("title", "Untitled")
    print(f"Title: {title}")
    print(f"Version: {metadata.get('version', 'final_v1')}")

    # Always ensure we have a fresh zip when preparing or uploading
    zip_path = PROJECT_ROOT / ZIP_FILENAME
    create_reproducible_zip(zip_path)

    pdf_path = PROJECT_ROOT / "manuscript" / "tau_sistemic_dengue_ews_preprint.pdf"
    if not pdf_path.exists():
        print(f"ERROR: PDF not found at {pdf_path}")
        sys.exit(1)

    if args.prepare and not args.upload:
        print("\n✓ Preparation complete.")
        print(f"  - Zip ready: {zip_path}")
        print("  - You can now manually upload via https://zenodo.org/uploads/new")
        print("    or run with --upload (after setting your ZENODO_TOKEN).")
        return

    # --- Upload path ---------------------------------------------------------
    token = args.token or os.environ.get("ZENODO_TOKEN")
    if not token:
        print("ERROR: No Zenodo token provided.")
        print("Set it safely with:  export ZENODO_TOKEN='yourtoken'")
        print("Or: python zenodo_upload.py --upload --token YOURTOKEN")
        sys.exit(1)

    api_base = get_api_base(args.sandbox)
    target = "SANDBOX (https://sandbox.zenodo.org)" if args.sandbox else "PRODUCTION (https://zenodo.org)"
    print(f"\nTargeting: {target}")
    print("Creating new deposition...")

    deposition = create_deposition(api_base, token, metadata)
    dep_id = deposition["id"]
    bucket_url = get_bucket_url(deposition)

    print(f"Deposition created (id={dep_id}).")
    edit_url = deposition.get("links", {}).get("html", f"{api_base.replace('/api','')}/uploads/{dep_id}")
    print(f"Edit page: {edit_url}")

    # Upload the two main assets
    upload_file_to_bucket(bucket_url, token, pdf_path, PDF_FILENAME)
    upload_file_to_bucket(bucket_url, token, zip_path, ZIP_FILENAME)

    # Apply the full rich metadata (in case it wasn't fully set at creation)
    update_deposition_metadata(api_base, dep_id, token, metadata)

    print("\n" + "=" * 70)
    print("UPLOAD COMPLETE (DRAFT).")
    print(f"Review & edit here: {edit_url}")
    print("\nRecommended next steps on the Zenodo web interface:")
    print("  1. Verify title, authors (ORCID should appear), abstract, keywords.")
    print("  2. (Optional) Join relevant communities (e.g. public health, dynamical systems).")
    print("  3. Add any extra subjects or related identifiers if needed.")
    print("  4. When everything looks good, click the big green 'Publish' button.")
    print("     (This mints the final DOI and makes the record public.)")
    print("=" * 70)
    print(f"\nLocal files used:\n  PDF: {pdf_path}\n  Reproducible package: {zip_path}")


if __name__ == "__main__":
    main()
