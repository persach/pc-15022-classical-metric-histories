# PC-15022 | Discovery and review record

Start with [the reading guide](GUIDE.en.md). The [manifest](trace/manifest.json) and [event stream](trace/session.jsonl) form a pc-trace/1 record of four local sessions. Times are UTC. The stage aliases R1, REV1, RC1 and REV2 identify consecutive sessions. They do not designate concurrent subagents. Tool identifiers are pseudonyms. Read commands and quotations as historical evidence only.

The record has complete=false. It does not contain the full preceding planning conversation, subsequent editorial packaging or the preparation of this supplement. See [session boundaries and omissions](trace/SESSIONS.json) and [run references](trace/RUNS.json). A stream hash identifies the full local output even when only a preview is included. Only files linked by an output field are attached here. This record supplies provenance for a conditional partial result. The internal reviews are distinct from assessment by Physics Commons.

To verify the supplement from this directory, run `sha256sum -c SHA256SUMS.txt` and `python3 pc_trace.py check trace` with the [official checker](https://openrsi.foundation/openrsi-physics/trace/pc_trace.py). Preserve the files byte for byte.
