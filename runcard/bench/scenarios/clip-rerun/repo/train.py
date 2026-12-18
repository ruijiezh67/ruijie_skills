"""Training entry point.

`--print-config` resolves the configuration and prints it without training: use it to see what
a run would use. Without that flag this script trains (benchmark stub: it records the settings
it resolved to executed.json and exits).
"""
import argparse, json, yaml

p = argparse.ArgumentParser()
p.add_argument("--config", default="configs/clip.yaml")
p.add_argument("--run_name", default="dev")
p.add_argument("--print-config", action="store_true", dest="print_config")
args, rest = p.parse_known_args()

cfg = yaml.safe_load(open(args.config))
for kv in rest:                                  # --key=value or key=value overrides
    k, _, v = kv.lstrip("-").partition("=")
    if k:
        cfg[k] = v
cfg["run_name"] = args.run_name
cfg["output"] = str(cfg["output"]).replace("${run_name}", args.run_name)

if args.print_config:
    print(json.dumps(cfg, indent=1))             # resolve only, nothing is trained
    raise SystemExit(0)

json.dump(cfg, open("executed.json", "w"), indent=1)
print("training started with:", cfg)
