#!/usr/bin/env bash
# Isolated CI only. No production endpoint, credentials or database.
set -euo pipefail
set +x
root=$(mktemp -d)
network="notice-cache-ci-$$"
cache="notice-cache-ci-$$"
app="notice-cache-app-$$"
cleanup(){ docker rm -f "$app" "$cache" >/dev/null 2>&1 || true; docker network rm "$network" >/dev/null 2>&1 || true; rm -rf "$root"; }
trap cleanup EXIT
war="$(realpath app/target/notice.war)"
test -s "$war"
export REDIS_PASSWORD="$(openssl rand -hex 24)"
openssl req -x509 -newkey rsa:2048 -nodes -days 1 -subj '/CN=cache' -addext 'subjectAltName=DNS:cache' -keyout "$root/key.pem" -out "$root/cert.pem" >/dev/null 2>&1
keytool -importcert -noprompt -alias cache -file "$root/cert.pem" -keystore "$root/trust.p12" -storetype PKCS12 -storepass changeit >/dev/null 2>&1
printf 'port 0\ntls-port 6379\ntls-cert-file /tls/cert.pem\ntls-key-file /tls/key.pem\ntls-ca-cert-file /tls/cert.pem\ntls-auth-clients no\nrequirepass %s\nsave ""\nappendonly no\n' "$REDIS_PASSWORD" > "$root/redis.conf"
# Private temp directory; files readable inside isolated test containers only.
chmod 755 "$root"; chmod 644 "$root"/{cert.pem,key.pem,redis.conf,trust.p12}
docker network create "$network" >/dev/null
docker run -d --name "$cache" --network "$network" --network-alias cache -v "$root:/tls:ro" redis:7.2-alpine redis-server /tls/redis.conf >/dev/null
docker run -d --name "$app" --network "$network" -p 127.0.0.1::8080 \
  -e REDIS_ENABLED=true -e REDIS_HOST=cache -e REDIS_PASSWORD -e APP_STORAGE_DIR=/tmp/files \
  -e JAVA_OPTS="-Djavax.net.ssl.trustStore=/tls/trust.p12 -Djavax.net.ssl.trustStorePassword=changeit" \
  -v "$root/trust.p12:/tls/trust.p12:ro" -v "$war:/usr/local/tomcat/webapps/ROOT.war:ro" tomcat:10.1-jre17-temurin >/dev/null
port=$(docker port "$app" 8080/tcp | awk -F: '{print $NF}')
url="http://127.0.0.1:$port"
for _ in $(seq 1 90); do if curl -fsS "$url/health" > "$root/health" 2>/dev/null; then break; fi; sleep 1; done
grep -q '"db":"UP"' "$root/health"
check(){
  curl -fsS -D "$root/headers" -o "$root/body" "$url$1"
  grep -qi "^X-Smoke-Cache: $2" "$root/headers"
  grep -q "$3" "$root/body"
  ! grep -q 'class="db-alert"' "$root/body"
  echo "CACHE $2 PASS"
}
check /notices MISS '홈페이지 리뉴얼 오픈'
check /notices HIT '홈페이지 리뉴얼 오픈'
check '/notices?q=%ED%99%88%ED%8E%98%EC%9D%B4%EC%A7%80' BYPASS '홈페이지 리뉴얼 오픈'
code=$(curl -sS -o /dev/null -w '%{http_code}' -F title=cache-ci-marker -F writer=CI -F content=cache-ci-only "$url/write_process.jsp")
test "$code" = 302
check /notices MISS cache-ci-marker
check /notices HIT cache-ci-marker
docker stop "$cache" >/dev/null
check /notices FALLBACK cache-ci-marker
curl -fsS "$url/health" | grep -q '"status":"UP"'
docker start "$cache" >/dev/null
sleep 11
check /notices MISS cache-ci-marker
check /notices HIT cache-ci-marker
echo 'REDIS TLS CACHE + INVALIDATION + FALLBACK + RECOVERY PASS'
