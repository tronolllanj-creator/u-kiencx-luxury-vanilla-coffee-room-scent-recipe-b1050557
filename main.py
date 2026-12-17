import os
import sys

TEXT = "Luxury Vanilla Coffee Room Scent\nWater bath 300 ml, coffee grounds 12 g, vanilla pod 1 halved lengthwise, vanilla extract 5 ml, honey 5 ml, ground cinnamon 1 g, whole clove 1, orange peel 3 g, salt pinch\n1. Heat water to 70 C in a wide pot.\n2. Combine all ingredients in a clean heatproof jar.\n3. Lower jar into water bath, steep 20 minutes.\n4. Lift jar out, let cool uncovered 10 minutes.\n5. Strain through fine mesh into a shallow ceramic dish.\nKeep below boiling, never leave unattended, room use only, no skin contact, no open flames.\nScent: deep roasted coffee cradled in rich vanilla cream, lifted by bright orange zest and warm spice, lingering like a quiet cafe at first light."

def main() -> int:
    content = TEXT + '\n'
    if not (1 <= len(content) <= 800 and content.strip()):
        raise ValueError('content validation failed')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    out_path = out_dir + os.sep + 'entry.txt'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(content)
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass
    print(f'{out_path} {len(content)}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
