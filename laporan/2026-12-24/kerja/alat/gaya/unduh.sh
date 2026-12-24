cd /tmp/ev/lukis/m
g(){ mkdir -p "$(dirname "$2")"; curl -sL --retry 3 -o "$2" "https://huggingface.co/$1" ; ls -la "$2" | awk '{print $5,$9}'; }
R=samabogbog/dreamshaper-xl-v2-turbo-openvino
curl -s "https://huggingface.co/api/models/$R/tree/main?recursive=true" | python3 -c "import json,sys; [print(f['path'],f.get('size',0)) for f in json.load(sys.stdin) if f.get('type')=='file']" > daftar.txt; cat daftar.txt
mkdir -p ds; for f in $(awk '{print $1}' daftar.txt | grep -v "gitattributes\|README"); do g $R/resolve/main/$f ds/$f; done; echo SELESAI
