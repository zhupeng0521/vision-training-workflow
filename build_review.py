"""Render a self-contained visual training report from a project manifest."""
import argparse
import base64
import json
import mimetypes
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text())
    root = args.manifest.parent
    template = Path(__file__).resolve().parents[1] / 'assets/training-review.html'

    def embed(item):
        caption, relative = item
        path = root / relative
        mime, _ = mimetypes.guess_type(path)
        if mime not in {'image/png', 'image/jpeg', 'image/webp'}:
            raise ValueError(f'Unsupported report image: {path}')
        return caption, f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode('ascii')

    for sample in manifest['samples']:
        sample['images'] = [embed(asset) for asset in sample['images']]
    manifest['gallery'] = [embed(asset) for asset in manifest['gallery']]
    for sample in manifest.get('validation', {}).get('samples', []):
        sample['original'] = embed(('', sample['original']))[1]
        for run in sample.get('runs', []):
            run['image'] = embed(('', run['image']))[1]
    for group in manifest.get('roundGroups', []):
        for item in group['rounds']:
            if item.get('preview'):
                item['preview'] = embed(('', item['preview']))[1]
    payload = json.dumps(manifest, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(template.read_text().replace('__REPORT_DATA__', payload), encoding='utf-8')


if __name__ == '__main__':
    main()
