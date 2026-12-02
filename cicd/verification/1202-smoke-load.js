// Reproduction of the test settings used on 2026-12-02.
// Run manually only on an authorized test target with the owner's approval.
// BASE_URL must be explicitly provided; no deployment or writes.
import http from 'k6/http';
import { check, sleep } from 'k6';
import { Rate } from 'k6/metrics';

const cacheHit = new Rate('cache_hit_rate');
const vus = Number(__ENV.VUS || 10);
if (![10,30,100,300].includes(vus)) throw new Error('Use a documented VU level');
const base = (__ENV.BASE_URL || '').replace(/\/$/, '');
if (!/^https:\/\/[^/]+$/.test(base)) throw new Error('Set authorized HTTPS BASE_URL');

export const options = {
    vus,
    duration: '60s',
    summaryTrendStats: ['avg','min','med','max','p(90)','p(95)','p(99)'],
    thresholds: {
        http_req_failed: [{threshold:'rate<0.01',abortOnFail:true,delayAbortEval:'10s'}],
        http_req_duration: [{threshold:'p(95)<1000',abortOnFail:true,delayAbortEval:'10s'}],
        checks: ['rate>0.99']
    }
};
export default function () {
    const res = http.get(base + '/notices', {timeout:'5s',redirects:0});
    check(res, {'HTTP 200': r => r.status === 200});
    cacheHit.add(res.headers['X-Smoke-Cache'] === 'HIT');
    sleep(1);
}
