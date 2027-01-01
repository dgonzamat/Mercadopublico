c="$1"; for t in 1 2 3;do k=$(curl -s -A "Mozilla/5.0 (X11; Linux x86_64) Chrome/120" "https://commons.wikimedia.org/wiki/Category:$c" -o /tmp/cat.html -w '%{http_code}'); [ $k = 429 ] && sleep 20 || break; done
echo "== $c $k"; grep -oE 'href="/wiki/(File|Category):[^"]+"' /tmp/cat.html | grep -v "$c" | sort -u | sed 's/href="\/wiki\///;s/"$//' | head -${2:-60}
